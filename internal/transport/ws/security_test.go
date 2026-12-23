package ws

import (
	"encoding/json"
	"net/http/httptest"
	"testing"
)

func joinRequest(t *testing.T, room string) []byte {
	t.Helper()
	payload, _ := json.Marshal(map[string]string{"room": room})
	raw, _ := json.Marshal(Message{Type: "room:join", Payload: payload})
	return raw
}

func member(h *Hub, room, student string) bool {
	h.mu.RLock()
	defer h.mu.RUnlock()
	return h.rooms[room][student]
}

func TestStudentCannotJoinAnotherStudentsPrivateRoom(t *testing.T) {
	hub := NewHub()
	attacker := NewClient(hub, nil, "attacker")
	attacker.handleMessage(joinRequest(t, "user:victim"))
	if member(hub, "user:victim", "attacker") {
		t.Fatal("a student subscribed to another student's private room")
	}
	var reply Message
	if err := json.Unmarshal(<-attacker.Send, &reply); err != nil || reply.Type != MsgError {
		t.Fatalf("refusal must be reported as an error message, got %+v (%v)", reply, err)
	}
}

func TestStudentCanJoinOwnPrivateRoomAndSharedRooms(t *testing.T) {
	hub := NewHub()
	student := NewClient(hub, nil, "s-1")
	student.handleMessage(joinRequest(t, "user:s-1"))
	student.handleMessage(joinRequest(t, "license:PPL"))
	if !member(hub, "user:s-1", "s-1") || !member(hub, "license:PPL", "s-1") {
		t.Fatal("legitimate subscriptions were refused")
	}
}

func TestOriginCheckRejectsCrossSiteBrowsers(t *testing.T) {
	for _, tc := range []struct {
		origin string
		want   bool
	}{
		{"", true},                         // non-browser client: no Origin header
		{"https://aeropath.example", true}, // same host as the request
		{"https://evil.example", false},
		{"null", false},
	} {
		req := httptest.NewRequest("GET", "https://aeropath.example/api/ws", nil)
		if tc.origin != "" {
			req.Header.Set("Origin", tc.origin)
		}
		if got := sameOrigin(req); got != tc.want {
			t.Errorf("origin %q: got %v, want %v", tc.origin, got, tc.want)
		}
	}
}
