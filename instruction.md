An Apache-style access log is available at `/app/access.log`.

Parse the log and write a JSON report to `/app/report.json`. The report must be a
single JSON object with exactly the following three keys:

| Key              | Type    | Value                                              |
|------------------|---------|----------------------------------------------------|
| `total_requests` | integer | Total number of log lines                          |
| `unique_ips`     | integer | Number of distinct client IP addresses in the log  |
| `top_path`       | string  | URL path that appears in the most requests         |

**Success criteria**

1. `/app/report.json` exists and contains valid JSON.
2. `total_requests` is the correct integer count of all log lines.
3. `unique_ips` is the correct integer count of distinct client IP addresses.
4. `top_path` is the string URL path with the highest request count.
