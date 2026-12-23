package auth

import (
	"strings"
	"testing"
)

func TestValidateSecretRejectsForgeableSecrets(t *testing.T) {
	for name, secret := range map[string]string{
		"empty":      "",
		"whitespace": "   ",
		"too short":  strings.Repeat("a", MinSecretLength-1),
	} {
		t.Run(name, func(t *testing.T) {
			if err := ValidateSecret(secret); err == nil {
				t.Fatalf("secret %q accepted; tokens could be forged", secret)
			}
		})
	}
}

func TestValidateSecretAcceptsLongSecret(t *testing.T) {
	if err := ValidateSecret(strings.Repeat("k", MinSecretLength)); err != nil {
		t.Fatalf("valid secret rejected: %v", err)
	}
}
