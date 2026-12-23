# GreenGrid Energy SLI and SLO

## Status

This document defines proposed objectives. It does not claim that historical production measurements meet them because the Azure deployment is pending.

## Availability SLI

For non-synthetic HTTP API traffic:

$$
Availability = \frac{successful\ requests}{total\ requests}
$$

A successful request has a non-5xx status code. `/health` is also treated as the explicit application health signal.

**Proposed SLO:** 99.5 percent availability over a rolling 30-day window.

The allowed 30-day error budget is:

$$
100\% - 99.5\% = 0.5\%
$$

This equals approximately 216 minutes in a 30-day period.

## Latency SLI

The Prometheus p95 request-duration measure is:

$$
p95 = histogram\_quantile(0.95, sum(rate(greengrid\_http\_request\_duration\_seconds\_bucket[5m]))\ by\ (le))
$$

**Proposed SLO:** 95 percent of requests complete in 1 second or less.

## Error-Rate SLI

$$
5xx\ Error\ Rate = \frac{5xx\ requests}{all\ requests}
$$

**Proposed SLO:** 5xx error rate below 5 percent during 5-minute windows.

## Error Budget

| Objective | 30-day budget |
|---|---:|
| 99.5 percent availability | 216 minutes |
| 95 percent latency under 1 second | 5 percent of observed requests |
| 5xx under 5 percent | 5 percent of observed 5-minute requests |

## Solar Operations SLI

Solar metrics are operational signals rather than availability measurements:

- `greengrid_total_generation_kw`
- `greengrid_installed_capacity_kw`
- `greengrid_facility_status`
- `greengrid_facility_generation_kw`

These values are synthetic and are not customer measurement data.

## Review Policy

At each phase integration, compare actual metrics with proposed objectives. Human review is required before changing an SLO or reducing an error-budget policy.
