## UI Automation – SauceDemo

A scalable UI automation framework developed using Playwright, Python and Pytest to demonstrate practical automation testing skills.

### Framework Features

- Page Object Model (POM)
- Reusable Pytest fixtures
- Session-scoped browser management
- Function-scoped browser context isolation
- Positive and negative login testing
- Data-driven testing using Pytest parameterization
- Centralized test configuration
- Playwright auto-retrying assertions

### Automated Test Coverage

| Module | Test Scenarios |
|---|---:|
| Login – Positive | 1 |
| Login – Negative | 6 |
| Total Login Scenarios | 7 |

### Execute Tests

```bash
python -m pytest ui_automation/tests/test_login.py -v
```

### Upcoming Enhancements

- End-to-end e-commerce automation
- API automation
- HTML test reporting
- Failure screenshots
- Cross-browser execution
- GitHub Actions CI/CD integration