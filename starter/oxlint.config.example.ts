// Example only. Copy to oxlint.config.ts and check the preset name against
// https://github.com/cloudflare/oxlint-config before use.
// Unverified: the import path and preset shape below follow that README as read on 2026-12-06; not run here.
import { defineConfig } from "oxlint";
import cloudflare from "@cloudflare/oxlint-config";

export default defineConfig({
  extends: [cloudflare],
});
