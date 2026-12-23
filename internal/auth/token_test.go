package auth

import (
	"testing"
	"time"

	"github.com/golang-jwt/jwt/v5"
)

func TestGenerateToken(t *testing.T) {
	t.Setenv("JWT_SECRET", "my-secret")
	t.Run("génération de token réussie", func(t *testing.T) {
		token, err := GenerateToken("student-123", "my-secret-key")
		if err != nil {
			t.Fatalf("GenerateToken a échoué: %v", err)
		}
		claims := jwt.MapClaims{}
		parsed, err := jwt.ParseWithClaims(token, claims, func(*jwt.Token) (interface{}, error) {
			return []byte("my-secret-key"), nil
		})
		if err != nil || !parsed.Valid {
			t.Fatalf("le token ne se relit pas avec son secret: %v", err)
		}
		if claims["student_id"] != "student-123" {
			t.Fatalf("student_id = %v", claims["student_id"])
		}
		exp, _ := claims.GetExpirationTime()
		if exp == nil || exp.Sub(time.Now()) < 23*time.Hour || exp.Sub(time.Now()) > 25*time.Hour {
			t.Fatalf("expiration attendue dans 24 h, obtenue %v", exp)
		}
	})

	t.Run("token différent pour des étudiants différents", func(t *testing.T) {
		token1, _ := GenerateToken("student-1", "secret")
		token2, _ := GenerateToken("student-2", "secret")
		if token1 == token2 {
			t.Fatal("deux tokens différents ne devraient pas être identiques")
		}
	})

	t.Run("token différent avec des secrets différents", func(t *testing.T) {
		token1, _ := GenerateToken("student-1", "secret-1")
		token2, _ := GenerateToken("student-1", "secret-2")
		if token1 == token2 {
			t.Fatal("deux tokens avec des secrets différents ne devraient pas être identiques")
		}
	})
}
