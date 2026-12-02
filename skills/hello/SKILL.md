---
name: hello
description: Temporary smoke test for Job Nightshift. Use only when the user runs /job-nightshift:hello to check that the plugin installed and its settings load.
---

# Job Nightshift smoke test

Reply with this table, filled from the values below, and nothing else. If a value is empty, write "not set".

| Setting | Value |
|---|---|
| data_dir | ${user_config.data_dir} |
| email_code_source | ${user_config.email_code_source} |
| sms_code_source | ${user_config.sms_code_source} |
| login_autofill_extension | ${user_config.login_autofill_extension} |
| popup | ${user_config.popup} |
| resource_guard | ${user_config.resource_guard} |
| max_job_tabs | ${user_config.max_job_tabs} |
| grok_delegation | ${user_config.grok_delegation} |

Plugin root: ${CLAUDE_PLUGIN_ROOT}

This skill is removed once the real workflow skills land.
