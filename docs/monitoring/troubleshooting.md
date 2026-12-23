# GreenGrid Monitoring Troubleshooting

## Prometheus Target Is Down

Check:

```bash
curl -fsS http://127.0.0.1:5000/metrics
docker compose ps
sudo ss -ltnp | grep 5000
```

If the container is running but metrics do not respond, inspect container logs and application startup output.

## Grafana Cannot Reach Prometheus

Check:

```bash
curl -fsS http://127.0.0.1:9090/-/healthy
systemctl status prometheus --no-pager
systemctl status grafana-server --no-pager
```

The Grafana data source URL must be `http://127.0.0.1:9090` when both services run on the Linux host.

## Prometheus Configuration Rejected

Validate before reload:

```bash
promtool check config monitoring/prometheus/prometheus.yml
promtool check rules monitoring/prometheus/alert_rules.yml
```

Restore the documented backup if a system configuration change is unsafe.

## Grafana Has No Dashboards

Import the JSON files from `monitoring/grafana/dashboards/` or copy the repository provisioning provider and dashboard directory to Grafana only after confirming it does not overwrite existing local configuration.

## Container Metrics Are Missing

Node Exporter supplies host metrics but not Docker container CPU and memory. Add cAdvisor only after reviewing port and security exposure.

## Controlled Failure Is Active

```bash
curl -fsS http://127.0.0.1:5000/health
```

Disable the controlled failure only after recording human approval for the simulated incident.
