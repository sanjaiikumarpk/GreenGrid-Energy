const $ = (id) => document.getElementById(id);

async function fetchJson(url) {
  const response = await fetch(url);
  if (!response.ok) {
    throw new Error(`Request failed: ${url} (${response.status})`);
  }
  return response.json();
}

function statusClass(status) {
  return status.toLowerCase().replaceAll(" ", "-");
}

function formatTimestamp(timestamp) {
  const date = new Date(timestamp);
  if (Number.isNaN(date.getTime())) return timestamp;
  return date.toLocaleString([], { dateStyle: "medium", timeStyle: "short" });
}

function renderFacilities(facilities) {
  $("facility-grid").innerHTML = facilities.map((facility) => `
    <article class="facility-card">
      <div class="facility-card-header">
        <div>
          <h3>${facility.name}</h3>
          <p class="facility-location">${facility.location}</p>
        </div>
        <span class="status-badge ${statusClass(facility.status)}">${facility.status}</span>
      </div>
      <div class="output-row">
        <span>${facility.current_output_kw} kW output</span>
        <strong>${facility.utilization_percent}%</strong>
      </div>
      <div class="progress-track" aria-label="${facility.utilization_percent}% of capacity">
        <div class="progress-value" style="width:${Math.min(facility.utilization_percent, 100)}%"></div>
      </div>
      <p class="last-updated">Capacity ${facility.capacity_kw} kW · Updated ${formatTimestamp(facility.last_updated)}</p>
    </article>
  `).join("");
}

function renderChart(facilities) {
  if (!window.Chart) return;
  const canvas = $("generation-chart");
  new Chart(canvas, {
    type: "bar",
    data: {
      labels: facilities.map((item) => item.name.replace(" Solar Park", "")),
      datasets: [
        {
          label: "Current output",
          data: facilities.map((item) => item.current_output_kw),
          backgroundColor: "#18845a",
          borderRadius: 3,
        },
        {
          label: "Capacity",
          data: facilities.map((item) => item.capacity_kw),
          backgroundColor: "#cfd8d3",
          borderRadius: 3,
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        y: { beginAtZero: true, grid: { color: "#edf1ef" }, ticks: { callback: (value) => `${value} kW` } },
        x: { grid: { display: false } }
      }
    }
  });
}

async function loadDashboard() {
  const loading = $("loading-state");
  const error = $("error-state");

  try {
    const [facilitiesPayload, summary, health] = await Promise.all([
      fetchJson("/api/facilities"),
      fetchJson("/api/summary"),
      fetchJson("/health"),
    ]);

    const facilities = facilitiesPayload.facilities;
    $("total-facilities").textContent = summary.total_facilities;
    $("total-capacity").textContent = summary.total_installed_capacity_kw;
    $("total-generation").textContent = summary.total_generation_kw;
    $("offline-count").textContent = summary.offline_count;
    $("offline-status-count").textContent = summary.offline_count;
    $("operational-count").textContent = summary.operational_count;
    $("warning-count").textContent = summary.warning_count;
    $("facility-status-summary").textContent = `${summary.operational_count} operational · ${summary.warning_count} warning`;

    const utilization = summary.total_installed_capacity_kw
      ? (summary.total_generation_kw / summary.total_installed_capacity_kw * 100).toFixed(1)
      : "0.0";
    $("fleet-utilization").textContent = `${utilization}% fleet utilization`;

    const liveDot = document.querySelector(".live-dot");
    liveDot.className = `live-dot ${health.status}`;
    $("system-state-text").textContent = health.status === "healthy" ? "System healthy" : "System unhealthy";

    renderFacilities(facilities);
    renderChart(facilities);
    loading.hidden = true;
  } catch (requestError) {
    loading.hidden = true;
    error.hidden = false;
    error.textContent = "Dashboard data is unavailable. Please retry in a moment.";
    console.error(requestError);
  }
}

document.addEventListener("DOMContentLoaded", loadDashboard);
