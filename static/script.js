// Friday Update — frontend logic. No dependencies.

const updatesList = document.getElementById('updates-list');
const addUpdateBtn = document.getElementById('add-update-btn');
const generateBtn = document.getElementById('generate-btn');
const formError = document.getElementById('form-error');
const seam = document.getElementById('seam');

const letterPlaceholder = document.getElementById('letter-placeholder');
const letterText = document.getElementById('letter-text');
const copyBtn = document.getElementById('copy-btn');
const copyConfirm = document.getElementById('copy-confirm');
const providerTag = document.getElementById('provider-tag');

const projectInput = document.getElementById('project-name');
const clientInput = document.getElementById('client-name');
const senderInput = document.getElementById('sender-name');

const DEFAULT_PLACEHOLDER = letterPlaceholder.textContent;

// ---------------------------------------------------------------------
// Weekday indicator — highlight today, Mon(1)..Fri(5)
// ---------------------------------------------------------------------

(function highlightToday() {
  const today = new Date().getDay(); // 0 = Sun ... 6 = Sat
  const dot = document.querySelector(`#week-dots li[data-day="${today}"]`);
  if (dot) dot.classList.add('is-today');
})();

// ---------------------------------------------------------------------
// Update rows — add / remove
// ---------------------------------------------------------------------

function makeRow(value = '') {
  const row = document.createElement('div');
  row.className = 'update-row';

  const input = document.createElement('input');
  input.type = 'text';
  input.className = 'update-input';
  input.placeholder = 'Another update…';
  input.value = value;

  const remove = document.createElement('button');
  remove.type = 'button';
  remove.className = 'row-remove';
  remove.setAttribute('aria-label', 'Remove this update');
  remove.textContent = '×';

  row.appendChild(input);
  row.appendChild(remove);
  return row;
}

addUpdateBtn.addEventListener('click', () => {
  const row = makeRow();
  updatesList.appendChild(row);
  row.querySelector('.update-input').focus();
});

updatesList.addEventListener('click', (e) => {
  if (!e.target.classList.contains('row-remove')) return;
  if (updatesList.children.length <= 1) return; // keep at least one row
  e.target.closest('.update-row').remove();
});

updatesList.addEventListener('keydown', (e) => {
  if (e.key !== 'Enter' || !e.target.classList.contains('update-input')) return;
  e.preventDefault();
  const row = makeRow();
  updatesList.appendChild(row);
  row.querySelector('.update-input').focus();
});

// ---------------------------------------------------------------------
// Generate
// ---------------------------------------------------------------------

function collectUpdates() {
  return Array.from(updatesList.querySelectorAll('.update-input'))
    .map((el) => el.value.trim())
    .filter(Boolean);
}

function setLoading(isLoading) {
  generateBtn.classList.toggle('is-loading', isLoading);
  generateBtn.disabled = isLoading;
}

function showError(message) {
  formError.textContent = message;
  formError.hidden = false;
}

function clearError() {
  formError.hidden = true;
  formError.textContent = '';
}

function triggerSeam() {
  seam.classList.remove('is-active');
  // Force reflow so the animation can restart if triggered again quickly.
  void seam.offsetWidth;
  seam.classList.add('is-active');
}

async function handleGenerate() {
  clearError();
  const updates = collectUpdates();

  if (updates.length === 0) {
    showError('Add at least one update before generating.');
    return;
  }

  setLoading(true);
  triggerSeam();
  copyBtn.hidden = true;
  copyConfirm.textContent = '';
  letterText.hidden = true;
  letterPlaceholder.hidden = false;
  letterPlaceholder.textContent = 'Writing your update…';

  const payload = {
    updates,
    project_name: projectInput.value.trim() || undefined,
    client_name: clientInput.value.trim() || undefined,
    sender_name: senderInput.value.trim() || undefined,
  };

  try {
    const res = await fetch('/friday-update', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });

    const data = await res.json().catch(() => null);

    if (!res.ok) {
      const detail = (data && data.detail) || `Request failed (${res.status}).`;
      throw new Error(detail);
    }

    letterText.textContent = data.email;
    letterText.hidden = false;
    letterPlaceholder.hidden = true;
    copyBtn.hidden = false;
    providerTag.textContent = data.provider ? `· via ${data.provider}` : '';
  } catch (err) {
    letterPlaceholder.textContent = DEFAULT_PLACEHOLDER;
    letterPlaceholder.hidden = false;
    letterText.hidden = true;
    showError(err.message || 'Something went wrong. Check the server logs.');
  } finally {
    setLoading(false);
  }
}

generateBtn.addEventListener('click', handleGenerate);

// ---------------------------------------------------------------------
// Copy to clipboard
// ---------------------------------------------------------------------

copyBtn.addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText(letterText.textContent);
    copyConfirm.textContent = 'Copied.';
    setTimeout(() => { copyConfirm.textContent = ''; }, 2500);
  } catch {
    copyConfirm.textContent = 'Could not copy — select the text manually.';
  }
});
