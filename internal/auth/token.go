package auth

import (
	"time"

	"github.com/golang-jwt/jwt/v5"
)

// GenerateToken crée un token JWT pour un étudiant.
//
// 🛡️ SÉCURITÉ :
//    - Expiration : 24h (pas de token permanent)
//    - Signature : HMAC-SHA256 (secret partagé)
//    - Claims : student_id (identifiant unique)
//
// 🧠 POURQUOI 24h ?
//    - Trop court : l'étudiant doit se reconnecter tout le temps
//    - Trop long : si le token est volé, l'attaquant a accès longtemps
//    24h est un bon compromis pour une appli de formation.
//
//    En production, on pourrait ajouter :
//    - Refresh token (7 jours) pour renouveler sans se reconnecter
//    - JTI (JWT ID) pour révoquer un token spécifique
func GenerateToken(studentID, secret string) (string, error) {
	claims := jwt.MapClaims{
		"student_id": studentID,
		"exp":        time.Now().Add(24 * time.Hour).Unix(),
		"iat":        time.Now().Unix(), // Issued At : quand le token a été créé
		"nbf":        time.Now().Unix(), // Not Before : pas valide avant cette date
	}
	token := jwt.NewWithClaims(jwt.SigningMethodHS256, claims)
	return token.SignedString([]byte(secret))
}
