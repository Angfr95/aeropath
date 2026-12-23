package middleware

import "strings"

// defaultTrustedProxies covers a reverse proxy on the same host or in a private
// (Docker, VPC) network. Requests from any other address cannot choose their
// client IP through X-Forwarded-For, so per-IP limits cannot be bypassed.
var defaultTrustedProxies = []string{
	"127.0.0.1/8", "::1/128", "10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16", "fc00::/7",
}

// TrustedProxies parses a comma-separated TRUSTED_PROXIES value, falling back to
// loopback and private networks when it is empty.
func TrustedProxies(value string) []string {
	var proxies []string
	for _, item := range strings.Split(value, ",") {
		if item = strings.TrimSpace(item); item != "" {
			proxies = append(proxies, item)
		}
	}
	if len(proxies) == 0 {
		return append([]string(nil), defaultTrustedProxies...)
	}
	return proxies
}
