# bKash Snapshot — Initial Technical Review

- Review date: 2026-12-11
- Scope: static inspection of selected package/configuration/manager/API files in the preserved 41-file snapshot.
- Review type: preliminary source review; not a full security audit.
- Runtime tests: NOT RUN
- PHP syntax lint: NOT RUN
- Composer dependency installation/audit: NOT RUN (Composer is not available in the review runtime).
- Live/sandbox payment tests: NOT RUN
- Production readiness: BLOCKED

## Findings

### F-01 — Payment B2C wrapper calls a method absent from its API class
- File: `src/Managers/Payment.php`
- The `b2cPayment()` manager method calls `$this->payoutApi->...->cancel(...)`.
- The corresponding `src/Apis/Payment/PayoutApi.php` defines `b2cPayment()`, not `cancel()`.
- Risk: the Payment manager's B2C payout wrapper appears to fail at runtime with an undefined-method error.
- Suggested repair: call the API class's `b2cPayment()` method, then add a focused unit/integration test before release.
- Status: STATIC DEFECT IDENTIFIED; NOT EXECUTED.

### F-02 — Laravel service-provider alias appears to map Checkout to the Tokenized binding
- File: `src/BkashServiceProvider.php`
- The provider binds `bkash.checkout` to `Checkout`, but the alias statement maps `bkash.tokenized` to `Checkout::class`.
- Risk: resolving the Checkout class alias may return the Tokenized service instead of the Checkout binding.
- Suggested repair: verify intended Laravel alias semantics and map `Checkout::class` to `bkash.checkout`; add container-resolution tests.
- Status: STATIC CONFIGURATION DEFECT SUSPECTED; NOT EXECUTED.

### F-03 — Legacy dependency/runtime constraints require compatibility review
- File: `composer.json`
- Declares PHP `>=5.6`, dependency `nahid/apiz` `4.*`, and `minimum-stability: dev`.
- Risk: the package's old minimum PHP floor and development stability setting can complicate reproducible installs and modern Laravel/PHP compatibility. The dependency's present maintenance/security state has not been verified.
- Suggested repair: inspect dependency release history/advisories, pin a tested compatible range, and run Composer validation plus security audit in a controlled environment.
- Status: REVIEW REQUIRED.

### F-04 — bKash API compatibility is unverified
- Configuration defaults the API version to `v1.2.0-beta` and sandbox mode to true.
- Risk: old endpoint/version assumptions may not match the currently authorized merchant product or current bKash API documentation.
- Suggested repair: compare every endpoint, payload, token flow, callback/notification behavior, and payout permission with current official documentation and merchant credentials in a sandbox.
- Status: NOT TESTED.

## Positive observations

- API base URLs are constructed with HTTPS.
- Credentials are read from Laravel environment configuration rather than hard-coded into the package defaults.
- Sandbox mode defaults to true.
- The upstream MIT LICENSE and copyright notice are preserved in the snapshot.

## Release gate

Do not promote this fork to production or use it for live payments. First resolve F-01 and F-02, verify dependency compatibility/security, run PHP lint and Composer checks, add tests for payment create/execute/query/refund/payout flows, and complete current official bKash sandbox validation using an authorized merchant account. This intake snapshot is a research artifact, not a payment product.
