"""Price the measured 12-sandbox fleet from listed rates (read Dec 17, 2026).
Competitor figures are listed/documented, never measured. No competitor account used."""
exec_seconds = 61.056   # sum of the 12 measured Floo exec walls, seconds
tasks, busy_s = 12, 2.0

# Floo small (1 vCPU, 512 MiB), listed $0.045/vCPU-hour + $0.015/GiB-hour, per second.
floo = exec_seconds * (0.045 + 0.5 * 0.015) / 3600

# E2B default (2 vCPU, 0.5 GiB), listed $0.000014/vCPU-s + $0.0000045/GiB-s.
# Hobby caps concurrency at 10; 12 at once needs Pro at $150/month plus usage (listed).
e2b_usage = exec_seconds * (2 * 0.000014 + 0.5 * 0.0000045)
e2b_pro_month = 150.0

# Daytona default small (1 vCPU, 1 GiB), listed $0.0504 + $0.0162 per hour.
# Tier 1 caps the org at 10 vCPU reserved; Tier 2 needs card + $25 top-up (documented).
daytona = exec_seconds * (0.0504 + 0.0162) / 3600

# Vercel Sandbox 1 vCPU / 2 GB, listed: memory $0.0212/GB-hour in 1-minute
# minimum increments, Active CPU $0.128/hour. Hobby caps at 10 concurrent.
vercel = tasks * (2 * 0.0212 / 60 + busy_s * 0.128 / 3600)

for name, v in [("floo_usage", floo), ("e2b_usage", e2b_usage),
                ("daytona_usage", daytona), ("vercel_usage", vercel)]:
    print(f"{name}: ${v:.6f}")
print(f"e2b_pro_plan_fee_month: ${e2b_pro_month:.2f} (before usage)")
