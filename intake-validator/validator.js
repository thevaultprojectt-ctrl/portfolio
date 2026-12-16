const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

function validate({ name = "", email = "", phone = "", consent = false }) {
  const errors = [];
  if (!name.trim()) errors.push("name");
  if (!EMAIL.test(email)) errors.push("email");
  if (phone.replace(/\D/g, "").length < 10) errors.push("phone");
  if (consent !== true) errors.push("consent");
  return errors;
}

// Only what is needed to debug: no name, no full email, no phone.
function safeForLog({ email = "" }) {
  return { email: email.replace(/^(.).*(@.*)$/, "$1***$2") };
}

module.exports = { validate, safeForLog };
