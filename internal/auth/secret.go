package auth

import (
	"fmt"
	"strings"
)

// MinSecretLength is the minimum HMAC key size accepted for signing tokens (256 bits).
const MinSecretLength = 32

// ValidateSecret refuses signing keys that would let anyone forge a token:
// an empty JWT_SECRET signs every token with an empty HMAC key.
func ValidateSecret(secret string) error {
	if strings.TrimSpace(secret) == "" {
		return fmt.Errorf("JWT_SECRET is empty")
	}
	if len(secret) < MinSecretLength {
		return fmt.Errorf("JWT_SECRET is %d bytes; at least %d required", len(secret), MinSecretLength)
	}
	return nil
}
