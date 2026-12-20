# Security Policy

## Scope & Hardware Safety Notice

`ellmos-robotics` (`open201miles/201miles-robotics`) implements the `ellmos.robotics.mcp.v1` tool surface, safety envelope validation, and persistent fail-closed E-Stop logic. All driver classes are currently simulation stubs (`"demo": true`); this package **must not be used to actuate physical hardware as is**.

## Supported Versions

| Version | Supported |
| --- | --- |
| `0.1.x` | Yes |

## Reporting a Vulnerability

Please do **not** open a public issue for security or safety-envelope vulnerabilities (such as E-Stop bypasses, permission-gate bypasses, or unsafe state handling).

1. **Primary channel:** [GitHub Private Vulnerability Reporting](https://github.com/open201miles/201miles-robotics/security/advisories/new) (enabled on this repository).
2. **Fallback channel:** Send details via email to `security@open-bricks.org`.

Include:
- Affected file(s) and version
- Minimal reproduction steps or test case
- Impact on fail-closed E-Stop, permission gating, or workspace/speed/force limits
