🔹 Parametrization vs Fixtures
Parametrization	                    Fixtures
Used for multiple inputs	    Used for setup/teardown
Data-driven testing	            Environment preparation
Runs same test multiple times	Reusable across tests
🔹 Skip  vs XFail
Skip	                               XFail
Test not executed	               Test executed
Used when feature missing	       Used when bug exists
No result	                       Reported as expected failure

🔹 Benefits of Plugins
Improve reporting (HTML reports)
Speed up execution (parallel runs)
Extend Pytest functionality easily
Useful in CI/CD pipelines