for (const form of document.querySelectorAll('form[data-contact-email]')) {
  const fallback = form.parentElement.querySelector('[data-contact-fallback]');
  const fields = Array.from(form.querySelectorAll('[required]'));
  const result = form.querySelector('[data-contact-result]');
  const draft = form.querySelector('[data-contact-draft]');

  function clearError(field) {
    field.removeAttribute('aria-invalid');
    field.removeAttribute('aria-describedby');
    document.getElementById(field.id + '-error').hidden = true;
  }

  form.addEventListener('input', (event) => {
    if (fields.includes(event.target)) clearError(event.target);
    result.hidden = true;
    draft.removeAttribute('href');
  });

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    let firstInvalid;
    for (const field of fields) {
      clearError(field);
      if (field.validity.valid && field.value.trim()) continue;
      const error = document.getElementById(field.id + '-error');
      error.hidden = false;
      field.setAttribute('aria-invalid', 'true');
      field.setAttribute('aria-describedby', error.id);
      firstInvalid ??= field;
    }
    if (firstInvalid) {
      result.hidden = true;
      draft.removeAttribute('href');
      firstInvalid.focus();
      return;
    }

    const entries = fields.map((field) => {
      const label = field.labels[0].textContent.trim();
      return label + ':\r\n' + field.value.trim().replace(/\r?\n/g, '\r\n');
    });
    const subject = encodeURIComponent(form.dataset.subject.replace(/[\r\n]/g, ' '));
    const body = encodeURIComponent(entries.join('\r\n\r\n'));
    draft.href = 'mailto:' + form.dataset.recipient + '?subject=' + subject + '&body=' + body;
    result.hidden = false;
    draft.focus();
  });

  form.hidden = false;
  if (fallback) fallback.hidden = true;
}
