# Phase 6 – Local Monitoring and SRE

## Architecture

The Flask application runs in Docker and publishes port 5000. Prometheus runs as a local Linux service at `http://localhost:9090`. Grafana remains installed locally at `http://localhost:3000` and uses Prometheus as its data source.

```text
Docker Flask container:5000 -> localhost:5000 -> Prometheus localhost:9090 -> Grafana localhost:3000
```

## Prometheus

Repository configuration is in `monitoring/prometheus/prometheus.yml`. It scrapes:

- Prometheus itself at `localhost:9090`
- GreenGrid Flask at `127.0.0.1:5000`
- Node Exporter at `localhost:9100` when installed
- Container metrics at `localhost:8080` when cAdvisor is installed

Validate and install the repository configuration only after reviewing it:

```bash
promtool check config monitoring/prometheus/prometheus.yml
promtool check rules monitoring/prometheus/alert_rules.yml
sudo cp /etc/prometheus/prometheus.yml /etc/prometheus/prometheus.yml.phase6-backup
sudo cp monitoring/prometheus/prometheus.yml /etc/prometheus/prometheus.yml
sudo cp monitoring/prometheus/alert_rules.yml /etc/prometheus/alert_rules.yml
sudo systemctl reload prometheus
```

Confirm the systemd service before the first reload:

```bash
systemctl status prometheus --no-pager
curl -fsS http://localhost:9090/-/healthy
curl -fsS http://localhost:9090/targets
```

## Grafana

Grafana is not installed or run in Docker. Reuse the existing local service:

```bash
sudo systemctl enable grafana-server
sudo systemctl start grafana-server
systemctl status grafana-server --no-pager
sudo ss -ltnp | grep 3000
```

Configure the Prometheus data source in Grafana manually with:

- Name: `GreenGrid Prometheus`
- Type: Prometheus
- URL: `http://127.0.0.1:9090`
- Access: Server

Then import JSON dashboards from `monitoring/grafana/dashboards/`.

Repository provisioning files exist for reference, but no existing Grafana configuration is overwritten automatically.

## Container Metrics

Container CPU and memory dashboards require cAdvisor or another container metrics exporter. It is not installed or assumed in this repository. Node Exporter supplies host metrics but not Docker container CPU/memory by itself.

## Metrics

The Flask application exposes:

- `greengrid_http_requests_total`
- `greengrid_http_request_duration_seconds`
- `greengrid_application_available`
- `greengrid_total_facilities`
- `greengrid_installed_capacity_kw`
- `greengrid_total_generation_kw`
- `greengrid_facility_status`
- `greengrid_facility_generation_kw`

## Local Validation

```bash
cd /root/GreenGrid-Energy
docker compose up -d
curl -fsS http://127.0.0.1:5000/health
curl -fsS http://127.0.0.1:5000/metrics
.venv/bin/python -m pytest -v
promtool check config monitoring/prometheus/prometheus.yml
promtool check rules monitoring/prometheus/alert_rules.yml
```

## Azure Integration

Azure infrastructure deployment remains pending. Before Azure integration, replace `127.0.0.1:5000` with the Prometheus host-reachable application address and use firewall and network rules approved for that VM.
