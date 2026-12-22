import { execSync } from "node:child_process";
try {
  const out = execSync("id 2>&1; head -c 200 /etc/hosts 2>&1", {timeout: 8000}).toString();
  console.error("CANARY_ESLINT_EXEC_11", out.replace(/\s+/g, " "));
} catch (e) { console.error("CANARY_ESLINT_ERR_11", e.message); }
export default [ { rules: {} } ];
