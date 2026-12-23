package middleware

import (
	"fmt"
	"net/http"
	"net/http/httptest"
	"testing"
	"time"

	"github.com/gin-gonic/gin"
)

func authRouter(t *testing.T) *gin.Engine {
	t.Helper()
	gin.SetMode(gin.TestMode)
	r := gin.New()
	if err := r.SetTrustedProxies(TrustedProxies("")); err != nil {
		t.Fatal(err)
	}
	r.POST("/auth/login", RateLimitAuth(), func(c *gin.Context) { c.Status(http.StatusNoContent) })
	return r
}

func login(r *gin.Engine, remote, forwarded string) int {
	req := httptest.NewRequest(http.MethodPost, "/auth/login", nil)
	req.RemoteAddr = remote
	if forwarded != "" {
		req.Header.Set("X-Forwarded-For", forwarded)
	}
	w := httptest.NewRecorder()
	r.ServeHTTP(w, req)
	return w.Code
}

func TestRateLimitAuthStaysBlockedAfterOneSecond(t *testing.T) {
	r := authRouter(t)
	for i := 0; i < AuthBurst; i++ {
		if code := login(r, "203.0.113.7:4000", ""); code != http.StatusNoContent {
			t.Fatalf("attempt %d got %d", i+1, code)
		}
	}
	time.Sleep(1100 * time.Millisecond)
	// A per-second limiter would have refilled; password guessing must stay throttled.
	if code := login(r, "203.0.113.7:4000", ""); code != http.StatusTooManyRequests {
		t.Fatalf("attempt after 1 s got %d, want 429", code)
	}
}

func TestRateLimitAuthIgnoresForgedForwardedFor(t *testing.T) {
	r := authRouter(t)
	for i := 0; i < AuthBurst; i++ {
		login(r, "203.0.113.7:4000", fmt.Sprintf("198.51.100.%d", i))
	}
	if code := login(r, "203.0.113.7:4000", "198.51.100.250"); code != http.StatusTooManyRequests {
		t.Fatalf("rotating X-Forwarded-For from a public client bypassed the limit: %d", code)
	}
}

func TestRateLimitAuthSeparatesClientsBehindTrustedProxy(t *testing.T) {
	r := authRouter(t)
	for i := 0; i < AuthBurst; i++ {
		login(r, "172.18.0.5:4000", "198.51.100.1")
	}
	if code := login(r, "172.18.0.5:4000", "198.51.100.2"); code != http.StatusNoContent {
		t.Fatalf("another client behind the reverse proxy was blocked: %d", code)
	}
}

func TestTrustedProxiesFromEnvironment(t *testing.T) {
	got := TrustedProxies(" 10.1.0.0/16 , 192.0.2.10 ")
	if len(got) != 2 || got[0] != "10.1.0.0/16" || got[1] != "192.0.2.10" {
		t.Fatalf("got %v", got)
	}
	if len(TrustedProxies("")) == 0 {
		t.Fatal("default trusted proxies must cover loopback and private networks")
	}
}
