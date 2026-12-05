const form = document.querySelector('#reserva-form');
const stockInput = document.querySelector('#stock');
const cantidadInput = document.querySelector('#cantidad');
const output = document.querySelector('#output');
const statusChip = document.querySelector('#status-chip');
const quickCases = document.querySelectorAll('[data-stock][data-cantidad]');

function setStatus(message, variant = '') {
  statusChip.textContent = message;
  statusChip.className = 'status-chip';

  if (variant) {
    statusChip.classList.add(`status-chip--${variant}`);
  }
}

function renderResponse(status, payload) {
  output.textContent = `HTTP ${status}\n${JSON.stringify(payload, null, 2)}`;
}

async function reservar() {
  setStatus('Consultando…', 'loading');
  output.textContent = 'Procesando la solicitud...';

  try {
    const response = await fetch('/api/reservar', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        stock: Number(stockInput.value),
        cantidad: Number(cantidadInput.value),
      }),
    });

    const payload = await response.json();
    renderResponse(response.status, payload);

    if (response.ok) {
      setStatus('Solicitud exitosa', 'success');
    } else {
      setStatus('Solicitud con error', 'error');
    }
  } catch (error) {
    setStatus('Error de conexión', 'error');
    output.textContent = `No fue posible consultar la API.\n${error.message}`;
  }
}

form.addEventListener('submit', (event) => {
  event.preventDefault();
  reservar();
});

quickCases.forEach((button) => {
  button.addEventListener('click', () => {
    stockInput.value = button.dataset.stock;
    cantidadInput.value = button.dataset.cantidad;
    reservar();
  });
});