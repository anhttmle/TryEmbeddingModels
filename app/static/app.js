const statusEl = document.querySelector("#status");
const modelSelect = document.querySelector("#embed-model");
const dimSelect = document.querySelector("#embed-dim");
let models = [];

function currentModel() {
  return models.find((model) => model.id === modelSelect.value);
}

function syncModel() {
  const model = currentModel();
  const nameEl = document.querySelector("#model-name");
  dimSelect.innerHTML = "";
  if (!model) {
    nameEl.textContent = "Không có model";
    return;
  }
  nameEl.textContent = model.name;
  const prefix = model.prefix.trim();
  document.querySelector("#embed-first").labels[0].querySelector("span").textContent = `tiền tố “${prefix}”`;
  document.querySelector("#embed-second").labels[0].querySelector("span").textContent =
    `cùng tiền tố “${prefix}”, có thể bỏ trống`;
  for (const dim of model.dims) {
    const option = document.createElement("option");
    option.value = String(dim);
    option.textContent = String(dim);
    dimSelect.appendChild(option);
  }
}

async function loadModels() {
  const response = await fetch("/api/models");
  models = await response.json();
  modelSelect.innerHTML = "";
  for (const model of models) {
    const option = document.createElement("option");
    option.value = model.id;
    option.textContent = model.name;
    modelSelect.appendChild(option);
  }
  modelSelect.disabled = models.length === 0;
  syncModel();
}

modelSelect.addEventListener("change", syncModel);

async function refreshHealth() {
  try {
    const response = await fetch("/api/health");
    const data = await response.json();
    statusEl.textContent = data.ready ? "Model sẵn sàng" : (data.detail || "Model chưa sẵn sàng");
    statusEl.className = data.ready ? "status ok" : "status bad";
  } catch {
    statusEl.textContent = "Không gọi được /api/health";
    statusEl.className = "status bad";
  }
}

function fillResult(el, html, raw) {
  el.hidden = false;
  el.innerHTML = html + `<details><summary>Raw output</summary><pre></pre></details>`;
  el.querySelector("pre").textContent = raw || "";
}

function showError(el, error) {
  el.hidden = false;
  el.innerHTML = `<p class="error"></p>`;
  el.querySelector(".error").textContent = error.message;
}

function previewLine(title, block) {
  if (!block) return "";
  return `${title} (${block.dim}): ${block.preview.join(", ")}`;
}

document.querySelector("#embed-run").addEventListener("click", async () => {
  const button = document.querySelector("#embed-run");
  const result = document.querySelector("#embed-result");
  button.disabled = true;
  result.hidden = false;
  result.innerHTML = `<p class="meta">Đang chạy model...</p>`;
  try {
    const response = await fetch("/api/embed", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        model: modelSelect.value,
        first: document.querySelector("#embed-first").value,
        second: document.querySelector("#embed-second").value,
        dim: Number(dimSelect.value),
      }),
    });
    const data = await response.json();
    if (!response.ok) {
      const detail = data.detail || "Lỗi không xác định";
      throw new Error(typeof detail === "string" ? detail : JSON.stringify(detail));
    }
    const cosine = typeof data.cosine === "number" ? data.cosine.toFixed(4) : "—";
    fillResult(
      result,
      `<p class="meta">Cosine · ${data.elapsed_ms} ms · dim ${data.dim}</p><p class="label"></p><p class="preview"></p><p class="preview"></p>`,
      JSON.stringify({ first: data.first?.vector, second: data.second?.vector }, null, 2),
    );
    result.querySelector(".label").textContent = cosine;
    const previews = result.querySelectorAll(".preview");
    previews[0].textContent = previewLine("Câu 1", data.first);
    previews[1].textContent = previewLine("Câu 2", data.second);
  } catch (error) {
    showError(result, error);
  } finally {
    button.disabled = false;
  }
});

loadModels().then(refreshHealth);
