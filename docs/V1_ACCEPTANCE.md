# V1.0 acceptance record

The default software runs offline with Python 3.11+ and a browser. The actual independent-directory installation, HTTP workflow and restart persistence were exercised locally. The CI test and release jobs passed. Chromium UI acceptance tested all business flows plus one actual JSON import, saved history, and downloaded reports. All screenshot artifact bytes were verified by SHA-256.

- Tested source commit: 2d23869b8ebafe2c6fcbf2be43e1e0e089e2461e
- CI: https://github.com/jambestwick/aqua-leak-intelligence/actions/runs/51871588981
- Screenshot artifact: 17881846712
- SHA-256: sha256:fb6b737d035d253f35b9224de9921afbc3245068575e88a916852129deae9894
- Local tests: two unittest cases (domain mode coverage and install/run/persistence scenario).
- Registration application field draft: prepared, applicant-specific fields blank.

A code freeze is an immutable source commitment; the release branch will point to this source plus documentary updates. Default mode does not require external datasets. The sample scenarios are simulated. The user interface and database are real; no claim of industry calibration is made.
