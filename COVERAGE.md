# Coverage

Core issues from the Jenkins security advisories published after 2.541.3, and where each fix comes from. Upstream commits are in [jenkinsci/jenkins](https://github.com/jenkinsci/jenkins), [jenkinsci/remoting](https://github.com/jenkinsci/remoting) and [jenkinsci/stapler](https://github.com/jenkinsci/stapler).

Plugin issues are not covered; see [Plugins](#plugins) for the ones whose fix does not install on 2.541.x.

## Fixed in the base LTS

2.541.3 itself fixes the core issues of the 2026-03-18 advisory. They are listed here because scanners still report them, against stock 2.541.3 as well: the GitHub advisory database gives 2.555 as the only fixed version and leaves out the 2.541.3 LTS fix (checked 2026-12-08). The [OpenVEX file](#scanners) of each release covers them.

| Issue | CVE | Fixed in |
| --- | --- | --- |
| SECURITY-3657 | CVE-2026-33001 | 2.541.3 |
| SECURITY-3674 | CVE-2026-33002 | 2.541.3 |

## 2026-06-10

| Issue | CVE | Patch | Upstream commit | Notes |
| --- | --- | --- | --- | --- |
| SECURITY-3707 | CVE-2026-53435 | jenkins/0002 | d739f6a626 | |
| SECURITY-3711, SECURITY-3755 | CVE-2026-53436, CVE-2026-53437 | jenkins/0004 | b32f2f27a8 | |
| SECURITY-3712 | CVE-2026-53438 | jenkins/0005 | a154e1108f | |
| SECURITY-3713 | CVE-2026-53439 | jenkins/0006 | 0586de4255 | |
| SECURITY-3721 | CVE-2026-53440 | jenkins/0007 | 38071826c9 | |
| SECURITY-3731 | CVE-2026-53441 | jenkins/0003 | 7c5fc12d3e | |
| SECURITY-3744 | CVE-2026-53442 | jenkins/0008 | 206f0b565f | |

## 2026-08-05

| Issue | CVE | Patch | Upstream commit | Notes |
| --- | --- | --- | --- | --- |
| SECURITY-3911 | CVE-2026-70426 | remoting/0001, jenkins/0025 | 931d3c9929 (Remoting) | Upstream moved core to a newer Remoting. Here the fix is applied to the 3352 line that 2.541.3 ships, as Remoting 3352.k2541.1. |
| SECURITY-3916 | CVE-2026-70430 | jenkins/0009, 0029, 0030 | ae40f05823 | Fix unchanged. The test is adapted: 2.541.x has Overall/Manage off by default and its global config form still needs `computerRetentionCheckInterval`. |
| SECURITY-3924 | CVE-2026-70429 | jenkins/0010 | 0e88fcee42 | |
| SECURITY-3927 | CVE-2026-70428 | jenkins/0011 | ce45d8b852 | |
| SECURITY-3930 | CVE-2026-70427 | jenkins/0012, 0028 | b27f846775 | 0028 adds a test import missing on 2.541.x. |
| SECURITY-3657 follow-up | none | jenkins/0001 | 3a903122db | "Limit SECURITY-3657 fix to controller JVM" (#26709), a follow-up fix shipped in the same LTS. |

## 2026-09-02

| Issue | CVE | Patch | Upstream commit | Notes |
| --- | --- | --- | --- | --- |
| SECURITY-3878 | CVE-2026-84649 | stapler/0004, jenkins/0026 | d7c3e58008 (Stapler), 95e24c6cfa | Upstream moved core to Stapler 2088, which needs commons-fileupload2 M5 (renamed methods that plugins may call). Here the fix is applied to the 2050 line that 2.541.3 ships, as Stapler 2050.k2541.1. |
| SECURITY-3879 | CVE-2026-84655 | stapler/0003, jenkins/0015 | 72e7fba79c (Stapler), e66b1900ce | |
| SECURITY-3908 | CVE-2026-84646 | jenkins/0019 | e7a5ee1107 | |
| SECURITY-3915 | CVE-2026-84647 | stapler/0001, jenkins/0013 | f76c715d7e (Stapler), 6f149299d5 | |
| SECURITY-3926 | CVE-2026-84654 | stapler/0002, jenkins/0014 | 077d046f15 (Stapler), ab7d8703cc | |
| SECURITY-3967 | CVE-2026-84648 | jenkins/0020 | bc925ea466 | |
| SECURITY-3972 | CVE-2026-84645 | jenkins/0018 | e174eeb116 | |
| SECURITY-3981 | CVE-2026-84653 | jenkins/0022 | 02282cd301 | |
| SECURITY-4006 | CVE-2026-84656 | jenkins/0016 | a853df5a24 | |
| SECURITY-4015 | CVE-2026-84657 | jenkins/0021 | 23ef179aa5 | |
| SECURITY-4016 | CVE-2026-84652 | jenkins/0017 | caf1847af2 | |
| SECURITY-4025 | CVE-2026-84651 | jenkins/0024 | fbc5ce3718 | |
| SECURITY-4032 | CVE-2026-84650 | jenkins/0023, 0027 | c29adc6755 | 2.541 has no `Cause.causeBag` field, so that annotation is dropped. `DefaultCrumbIssuer.excludeClientIPFromCrumb` is not transient on 2.541 and stays as it is. |

## 2026-10-28

| Issue | CVE | Patch | Upstream commit | Notes |
| --- | --- | --- | --- | --- |
| SECURITY-4122 | CVE-2026-117618 | jenkins/0045 | 477e19b2ff | Conflict: `doCreateFirstAccount` is not `synchronized` on 2.541.x; only the setup wizard check is added. |
| SECURITY-4123 | CVE-2026-117614 | jenkins/0033 | 76ad6bac19 | |
| SECURITY-4125 | CVE-2026-117612 | jenkins/0040 | 58eca68b71 | |
| SECURITY-4187 | CVE-2026-117615 | jenkins/0034 | c9c46ee9d7 | |
| SECURITY-4188 | CVE-2026-117616 | jenkins/0035 | 1390a29f9d | |
| SECURITY-4189 | CVE-2026-117619 | jenkins/0037 | 2b6428322e | |
| SECURITY-4206 | CVE-2026-117625 | jenkins/0038 | a4f0fbb815 | |
| SECURITY-4225 | CVE-2026-117613 | jenkins/0047, 0048 | fab7b78606, 392164f2d9 | 0047 is upstream #26918 (element checks in `PersistedList` and `CopyOnWriteList`), which the fix builds on. It was not a security fix by itself. |
| SECURITY-4226 | CVE-2026-117620 | jenkins/0046, 0049 | c2cb64475a | Conflict: `OldDataMonitor.report` has no `Run` check on 2.541.x; only the new check is added. 0049 adapts the test to the 2.541.x `doDiscard` signature. |
| SECURITY-4229 | CVE-2026-117623 | jenkins/0044 | 7ed966a1d7 | Conflict: 2.541.x has an older dropdown item template; the same change (`tooltip` instead of `data-html-tooltip`) is made there. |
| SECURITY-4232 | CVE-2026-117621 | jenkins/0043 | 1e856ee10b | Conflict: `BuildChildPaths` stays a class as on 2.541.x, and `getFirst()` becomes `get(0)` for Java 17. |
| SECURITY-4237 | CVE-2026-117626 | jenkins/0039 | 3e9af7eabc | |
| SECURITY-4243 | CVE-2026-117624 | jenkins/0041, 0042 | 4a3fc8d3b3, d39763f40a | |
| SECURITY-4248 | CVE-2026-117617 | jenkins/0036 | e0e2fd474f | |
| SECURITY-4249 | CVE-2026-117622 | jenkins/0032 | eefe8c4148 | |

Dependency updates for known vulnerabilities are listed separately: [Jetty](#jetty) and [Other dependencies](#other-dependencies).

## Jetty

2.541.3 ships Winstone `8.1029.vd3071f6b_5988` with Jetty 12.1.5. Vulnerability scanners report the Jetty advisories below against it. Builds from `2.541.3-k3` use Winstone `8.1029.k2541.1`, the same Winstone code rebuilt with Jetty 12.1.15 (`build.sh`, `jenkins/0050`). Upstream Jenkins moved to Jetty 12.1.13 in 2.580.1 and 12.1.14 in 2.580.2.

Advisories that [OSV](https://osv.dev) lists for the Jetty jars inside 2.541.3's `winstone.jar`, checked 2026-11-13. It lists none for the same jars at 12.1.15. Whether each issue can be reached in the way Jenkins configures Jetty has not been checked; the update is there so the code is fixed either way and scanners agree.

| Advisory | CVE | Severity | Fixed in Jetty | Summary |
| --- | --- | --- | --- | --- |
| [GHSA-xxh7-fcf3-rj7f](https://github.com/advisories/GHSA-xxh7-fcf3-rj7f) | CVE-2026-1605 | High | 12.1.6 | Gzip request memory leak |
| [GHSA-355h-qmc2-wpwf](https://github.com/advisories/GHSA-355h-qmc2-wpwf) | CVE-2026-2332 | High | 12.1.7 | HTTP request smuggling via chunked extension quoted-string parsing |
| [GHSA-7p3p-8qv8-m2vh](https://github.com/advisories/GHSA-7p3p-8qv8-m2vh) | CVE-2026-6790 | Moderate | 12.1.9 | HTTP Authority/Host mismatch |
| [GHSA-w7x5-g22v-xqhr](https://github.com/advisories/GHSA-w7x5-g22v-xqhr) | CVE-2026-8384 | Moderate | 12.1.9 | Path parameter traversal |
| [GHSA-2fvj-hgj9-j2gr](https://github.com/advisories/GHSA-2fvj-hgj9-j2gr) | CVE-2026-10050 | High | 12.1.10 | Digest authentication: lossy ISO-8859-1 encoding allows authentication bypass |
| [GHSA-f4v5-65jj-pcr2](https://github.com/advisories/GHSA-f4v5-65jj-pcr2) | CVE-2026-10051 | Moderate | 12.1.10 | Trailers leak across requests on HTTP/1.1 keep-alive connections |

## Other dependencies

Other libraries in 2.541.3's WAR that [OSV](https://osv.dev) lists advisories for, checked 2026-11-18 (Maven jars in `WEB-INF/lib`, and the `dependencies` in `package.json`, which webpack bundles into the WAR's JavaScript) and again 2026-12-07 against every package in the release's CycloneDX SBOM. The first check read the Maven metadata inside each jar; Spring's jars carry none, so it missed them. handlebars, lodash and Guava are updated from `2.541.3-k4`, Spring Framework and Spring Security from `2.541.3-k5`. As for Jetty, whether each issue can be reached in Jenkins has not been checked, except where noted.

| Library | 2.541.3 | Here | Patch | Upstream | Advisories fixed |
| --- | --- | --- | --- | --- | --- |
| handlebars (JavaScript) | 4.7.8 | 4.7.10 | jenkins/0051 | 3aff301a4f (4.7.9), 5ad1bcfd5b (4.7.10, in 2.580.2) | 11: [GHSA-2w6w-674q-4c4q](https://github.com/advisories/GHSA-2w6w-674q-4c4q), [GHSA-8r5x-fm3f-whwj](https://github.com/advisories/GHSA-8r5x-fm3f-whwj), [GHSA-p8wg-vrv2-v86f](https://github.com/advisories/GHSA-p8wg-vrv2-v86f) (Critical); [GHSA-3mfm-83xf-c92r](https://github.com/advisories/GHSA-3mfm-83xf-c92r), [GHSA-xhpv-hc6g-r9c6](https://github.com/advisories/GHSA-xhpv-hc6g-r9c6), [GHSA-9cx6-37pm-9jff](https://github.com/advisories/GHSA-9cx6-37pm-9jff), [GHSA-xjpj-3mr7-gcpf](https://github.com/advisories/GHSA-xjpj-3mr7-gcpf) (High); [GHSA-2qvq-rjwj-gvw9](https://github.com/advisories/GHSA-2qvq-rjwj-gvw9), [GHSA-7rx3-28cr-v5wh](https://github.com/advisories/GHSA-7rx3-28cr-v5wh), [GHSA-xw65-4hp5-5hc7](https://github.com/advisories/GHSA-xw65-4hp5-5hc7) (Moderate); [GHSA-442j-39wm-28r2](https://github.com/advisories/GHSA-442j-39wm-28r2) (Low) |
| lodash (JavaScript) | 4.17.21 | 4.18.1 | jenkins/0052 | edcf3892a8 (4.17.23), e19879e61f (4.18.1, in 2.580.2) | [GHSA-r5fr-rjxr-66jc](https://github.com/advisories/GHSA-r5fr-rjxr-66jc) (CVE-2026-4800, High), [GHSA-xxjr-mmjv-4gpg](https://github.com/advisories/GHSA-xxjr-mmjv-4gpg) (CVE-2025-13465, Moderate) |
| Guava | 33.5.0-jre | 33.7.2-jre | jenkins/0053 | 60dfb1a413 (weekly 2.585; 2.580.2 still has 33.7.1) | [GHSA-xxph-c9ww-hj94](https://github.com/advisories/GHSA-xxph-c9ww-hj94) (CVE-2026-102554, High) |
| Spring Framework | 6.2.14 | 6.2.19 | jenkins/0054 | none: 2.580.x moved to Spring Framework 7 | [GHSA-r5w3-xv2f-j59q](https://github.com/advisories/GHSA-r5w3-xv2f-j59q) (CVE-2026-41850, High); [GHSA-wxpp-56q6-5pcg](https://github.com/advisories/GHSA-wxpp-56q6-5pcg) (CVE-2026-41851), [GHSA-7m2p-62gw-p8qq](https://github.com/advisories/GHSA-7m2p-62gw-p8qq) (CVE-2026-41854) (Moderate); [GHSA-659m-px2c-25wj](https://github.com/advisories/GHSA-659m-px2c-25wj) (CVE-2026-41848), [GHSA-9f52-rjqv-25qv](https://github.com/advisories/GHSA-9f52-rjqv-25qv) (CVE-2026-41852) (Low) |
| Spring Security | 6.5.7 | 6.5.11 | jenkins/0054 | none: 2.580.x moved to Spring Security 7 | [GHSA-mf92-479x-3373](https://github.com/advisories/GHSA-mf92-479x-3373) (CVE-2026-22732, Critical); [GHSA-x2wq-9x2f-fhj7](https://github.com/advisories/GHSA-x2wq-9x2f-fhj7) (CVE-2026-22751), [GHSA-293q-567p-wmwq](https://github.com/advisories/GHSA-293q-567p-wmwq) (CVE-2026-47838), [GHSA-x2r2-rvhq-2mqv](https://github.com/advisories/GHSA-x2r2-rvhq-2mqv) (CVE-2026-41706) (Moderate); [GHSA-vxf7-qj7q-83fh](https://github.com/advisories/GHSA-vxf7-qj7q-83fh) (CVE-2026-22746, Low) |

2.541.3's JavaScript imports only `lodash/debounce`, and neither lodash advisory is about that function; the update keeps the bundled copy current. Upstream made the handlebars and lodash updates in two steps each, whose `yarn.lock` changes do not apply to 2.541.3. Patches 0051 and 0052 make the same `package.json` change and regenerate `yarn.lock` with the Yarn version 2.541.3 pins (4.12.0); the resulting entries match 2.580.2's, checksums included. Guava 33.7.2 also brings jspecify 1.0.1 (was 1.0.0), an annotations-only jar; `test/war-diff.sh` expects both new jar names.

6.2.19 and 6.5.11 are the newest releases on the Spring lines 2.541.3 ships, so only patch releases change; the Spring 7 lines upstream moved to are a larger change. Jenkins core's own code calls none of the Spring Framework APIs these advisories are about (SpEL, `UriComponentsBuilder`, `AntPathMatcher`); plugins can, since they see core's Spring classes.

Still listed by OSV and not changed here: Spring Framework 6.2.19 is affected by [GHSA-549f-4rpc-3rw9](https://github.com/advisories/GHSA-549f-4rpc-3rw9) (CVE-2026-59281, Moderate, XSS via `EscapedErrors`), fixed only in 7.0.9; Jenkins core does not use `EscapedErrors`. `commons-lang` 2.6 is affected by [GHSA-j288-q9x7-2f5v](https://github.com/advisories/GHSA-j288-q9x7-2f5v) (CVE-2025-48924), which has no fixed 2.x release; upstream 2.580.2 ships the same jar. `jenkins-core` itself is matched by version number to core advisories: see [Scanners](#scanners).

## Scanners

Scanners match `jenkins-core`, Remoting and Stapler by version number, so they report the core advisories above against these builds even though the fixes are in them. Each release from `2.541.3-k5` has `jenkins.war.openvex.json`, an [OpenVEX](https://openvex.dev) file that marks each CVE in the tables above, and in [Fixed in the base LTS](#fixed-in-the-base-lts), as fixed in that release. `scripts/openvex.py` writes it from this file. Pass it to the scanner:

```sh
trivy rootfs --vex jenkins.war.openvex.json jenkins.war
grype jenkins.war --vex jenkins.war.openvex.json
```

It marks nothing else. Dependency advisories that are not fixed here, such as the Spring Framework and commons-lang ones above, stay in the scan. Grype also reports advisories for the plugins bundled in `WEB-INF/detached-plugins`; those are plugins, see [Plugins](#plugins).

Grype matches by GHSA ID, so `scripts/openvex.py` adds the GHSA IDs that [OSV](https://osv.dev) lists for each CVE. On 2026-12-08 OSV had GHSA IDs only for the 2026-03-18 and 2026-06-10 issues, so scanners did not report the later ones at all, on these builds or on stock 2.541.3. When GHSA IDs appear for them, rerun the script to refresh the file.

Measured on `2.541.3-k5`, 2026-12-08 (Trivy 0.77.0, Grype 0.122.1):

| Scanner | Stock 2.541.3 | `2.541.3-k5` | `2.541.3-k5` with the OpenVEX file |
| --- | --- | --- | --- |
| Trivy | 30 | 12 | 2 (commons-lang, Spring Framework above) |
| Grype | 68 | 50 | 40 (the same 2, and 38 in bundled plugins) |

## Plugins

Most plugin fixes published since 2.541.3 still install on it: update those plugins as usual. The fixes below need a newer core, so on 2.541.x the newest version you can install is still affected. Update center data from 2026-12-09, plugins with a published fix only.

| Plugin | Installs | Newest on 2.541.x | Issue | CVE | Advisory | Fixed in | Needs core |
| --- | --- | --- | --- | --- | --- | --- | --- |
| workflow-cps | 224,024 | 4400.v300cf4f6cef5 | SECURITY-4152, sandbox bypass | CVE-2026-136834 | [2026-11-25](https://www.jenkins.io/security/advisory/2026-11-25/#SECURITY-4152) | 4403.4405.va_b_cdb_b_d0b_89f | 2.568.1 |
| workflow-multibranch | 220,908 | 841.vec5b_9e1806ec | SECURITY-3729, exposure of System-scoped credentials | CVE-2026-92130 | [2026-09-16](https://www.jenkins.io/security/advisory/2026-09-16/#SECURITY-3729) | 842.v3a_b_59b_57b_e6e | 2.555.3 |
| pipeline-groovy-lib | 195,050 | 798.v5cc688825312 | SECURITY-3815, CSRF | CVE-2026-84663 | [2026-09-02](https://www.jenkins.io/security/advisory/2026-09-02/#SECURITY-3815) | 805.va_fc79344957d | 2.555.1 |
| pipeline-groovy-lib | | | SECURITY-3796, path traversal | CVE-2026-92131 | [2026-09-16](https://www.jenkins.io/security/advisory/2026-09-16/#SECURITY-3796) | 806.v408277b_33d1d | 2.555.1 |
| config-file-provider | 94,685 | 1006.vc7366c201f57 | SECURITY-3809, credentials not masked in build log | CVE-2026-148501 | [2026-12-09](https://www.jenkins.io/security/advisory/2026-12-09/#SECURITY-3809) | 1016.v45ec4d9795b_c | 2.555.1 |
| warnings-ng | 18,389 | 13.10085.v94a_d6ca_82b_f6 | SECURITY-3937, stored XSS | CVE-2026-92134 | [2026-09-16](https://www.jenkins.io/security/advisory/2026-09-16/#SECURITY-3937) | 13.10223.10225.vcf001b_b_b_3a_90 | 2.555.3 |
| coverage | 16,940 | 2.3139.v731d2e83ea_8a_ | SECURITY-4118, stored XSS | CVE-2026-92135 | [2026-09-16](https://www.jenkins.io/security/advisory/2026-09-16/#SECURITY-4118) | 3.3325.3327.v26c59e218691 | 2.555.3 |
| azure-ad | 5,423 | 678.vf350db_9b_563a_ | SECURITY-3935, privilege escalation | CVE-2026-84672 | [2026-09-02](https://www.jenkins.io/security/advisory/2026-09-02/#SECURITY-3935) | 711.v34046f788fd7 | 2.555.3 |
| customizable-header | 5,192 | 295.v2544b_ca_19b_97 | SECURITY-4104, improper access control leads to XSS | CVE-2026-84673 | [2026-09-02](https://www.jenkins.io/security/advisory/2026-09-02/#SECURITY-4104) | 330.v8a_8d87511ea_1 | 2.555.3 |
| bitbucket-push-and-pull-request | 4,303 | 3.4.0 | SECURITY-3980, SSRF that can capture credentials | CVE-2026-92139 | [2026-09-16](https://www.jenkins.io/security/advisory/2026-09-16/#SECURITY-3980) | 4.1.0 | 2.555.3 |
| oras-artifact-manager | 0 | 15.vf6b_b_89da_9103 | SECURITY-4062, lack of job isolation | CVE-2026-148507 | [2026-12-09](https://www.jenkins.io/security/advisory/2026-12-09/#SECURITY-4062) | 25.v7ccd50b_f8895 | 2.568.3 |
| oras-parameters | 0 | 50.v2e55a_84cdd0d | SECURITY-4063, exposure of System-scoped credentials | CVE-2026-148506 | [2026-12-09](https://www.jenkins.io/security/advisory/2026-12-09/#SECURITY-4063) | 57.v51b_175e3db_c9 | 2.568.3 |

Jenkins shows these warnings on 2.541.x and keeps showing them. A plugin rebuilt here with the fix would show them too, because the update center's warning applies to every version on that plugin line, so this project does not ship plugins. The way off them is a core that runs on Java 21 (2.555.1 or later; 2.568.1 for workflow-cps, 2.568.3 for the ORAS plugins). If you depend on one of these plugins and cannot move yet, open an issue.

Jenkins also shows the 2026-11-25 warning [SECURITY-4325](https://www.jenkins.io/security/advisory/2026-11-25/#SECURITY-4325) for warnings-ng 13.10085.v94a_d6ca_82b_f6, because the update center's warning covers every version up to the fix. The advisory says only 13.10251.va_452d3553728 and later are affected, so that version is not, and the table does not list it.

SBOM scanners also report plugins that the WAR bundles in `WEB-INF/detached-plugins` (for example `script-security`, `matrix-auth`, `jackson2-api`, `mina-sshd-api-core`, `bouncycastle-api`), and the libraries inside them. These are the same versions stock 2.541.3 bundles; Jenkins only installs them when an older setup needs a plugin split out of core, and they are updated from the update center like any other plugin.

## Patches that are not security fixes

| Patch | Upstream | Why |
| --- | --- | --- |
| stapler/0005 | none yet (still on Stapler master) | `QueryParameterAnnotationProcessor` skipped some `.stapler` files depending on HashSet order, which made the WAR non-reproducible. No runtime effect. |
| jenkins/0031 | 06a41152b3 | Test only. `QueueTest.testGetCauseOfBlockageForNonConcurrentFreestyle` could fail in teardown while a build was still writing `build.xml`. |
