package middleware

import (
	"net/http"
	"net/http/httptest"
	"testing"
	"time"

	"github.com/gin-gonic/gin"
	"github.com/golang-jwt/jwt/v5"
)

const testSecret = "0123456789abcdef0123456789abcdef"

func signed(t *testing.T, claims jwt.MapClaims) string {
	t.Helper()
	token, err := jwt.NewWithClaims(jwt.SigningMethodHS256, claims).SignedString([]byte(testSecret))
	if err != nil {
		t.Fatal(err)
	}
	return token
}

func authStatus(t *testing.T, header string) (int, string) {
	t.Helper()
	gin.SetMode(gin.TestMode)
	r := gin.New()
	seen := ""
	r.GET("/", RequireAuth(testSecret), func(c *gin.Context) {
		seen = c.GetString("student_id")
		c.Status(http.StatusNoContent)
	})
	req := httptest.NewRequest(http.MethodGet, "/", nil)
	if header != "" {
		req.Header.Set("Authorization", header)
	}
	w := httptest.NewRecorder()
	r.ServeHTTP(w, req)
	return w.Code, seen
}

func TestRequireAuthAcceptsValidToken(t *testing.T) {
	token := signed(t, jwt.MapClaims{"student_id": "s-1", "exp": time.Now().Add(time.Hour).Unix()})
	code, seen := authStatus(t, "Bearer "+token)
	if code != http.StatusNoContent || seen != "s-1" {
		t.Fatalf("got %d with student %q", code, seen)
	}
}

func TestRequireAuthRejectsTokenWithoutStudentID(t *testing.T) {
	token := signed(t, jwt.MapClaims{"exp": time.Now().Add(time.Hour).Unix()})
	if code, _ := authStatus(t, "Bearer "+token); code != http.StatusUnauthorized {
		t.Fatalf("token without student_id got %d, want 401", code)
	}
}

func TestRequireAuthRejectsNonStringStudentID(t *testing.T) {
	token := signed(t, jwt.MapClaims{"student_id": 42, "exp": time.Now().Add(time.Hour).Unix()})
	if code, _ := authStatus(t, "Bearer "+token); code != http.StatusUnauthorized {
		t.Fatalf("numeric student_id got %d, want 401", code)
	}
}

func TestRequireAuthRejectsExpiredToken(t *testing.T) {
	token := signed(t, jwt.MapClaims{"student_id": "s-1", "exp": time.Now().Add(-time.Minute).Unix()})
	if code, _ := authStatus(t, "Bearer "+token); code != http.StatusUnauthorized {
		t.Fatalf("expired token got %d, want 401", code)
	}
}

func TestRequireAuthRejectsMissingToken(t *testing.T) {
	if code, _ := authStatus(t, ""); code != http.StatusUnauthorized {
		t.Fatalf("missing token got %d, want 401", code)
	}
}
