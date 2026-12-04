# Historical Kit checksum migration

Status: migration decision
Last aligned: 2026-12-04
Audience: Kit maintainers and release reviewers
Runtime impact: Kit source integrity verification
Authority: owner-approved migration on `new_version`

For each path below the accepted reference is the **unmodified file blob** in `6e6ccbde76d329cfc275ee33bacb7e428cc02be3`. Both digest columns are SHA-256 of file bytes. The old digest comes from that commit's manifest. None of these eleven file contents was edited for the migration.

The prior audit reproduced 153 mismatches with LF and 13 with mixed endings. For the remaining eleven, current text matched Git after CRLF normalization, but reproducing the historical checksum was unsuccessful. On 2026-12-04 we also inspected the contents of all 13 published ZIP assets listed on the repository releases endpoint (v3.11.0 through v4.5.0). None of the 4,599 archived file members matched any of the eleven old digests, including when matched independently of filename. These are releases of the repository, not a verified original distribution of the `new_version` snapshot. The table records the absence of confirmation; it does not establish a content change or a particular historical line-ending pattern.

| Kit-relative file | Commit introducing old checksum | Old checksum | Old bytes confirmed | Accepted blob SHA-256 at the reference revision |
|---|---|---|---|---|
| `EXISTING_PROJECT_ADOPTION_GUIDE.md` | `8fb02b9` | `0abfe962d817696c6f6f495ce11c79cef4ad14bf133e447956c30d77611d8b50` | Unconfirmed | `410a5d145fff071df2f62d47366799fe8ba57badcdcdc2e0e51cc29ab068cd1b` |
| `MANIFEST.md` | `6e6ccbd` | `12530745d97fb5c56174e339a054a151189a553d698c2fe2136f1dc9cb55aed7` | Unconfirmed | `31a48a03ecdd3539d15a6226ce565ae563c688231c05af1213edc53ab9dcb29e` |
| `MEMORY_SCHEMA_REFERENCE.yaml` | `86ffff5` | `dc0ed013fb40e296b6844c18925016ced85d945d99ddd5b8a5a93909a08ccf22` | Unconfirmed | `70ddbf414d48844a7b606e34f7c537434207dfd4e9528dfa78d6dad6cf88f15a` |
| `README.md` | `8fb02b9` | `690955fdf13581b647aed44facccaa4215ec9882f731763bdaac8eb334fd8058` | Unconfirmed | `401975dc9505ba32fef83653be8520d6e3877fcb6c662f9a1edb92176042a599` |
| `SOURCE_AUTHORITY_TEMPLATE.yaml` | `86ffff5` | `867d312d7e2b515065247d80ed2bbb15b30183435cfc9ad6a1115516e41365e8` | Unconfirmed | `55bfa92b0fadc76ec7f92a157964f788bee730382036e3e0be19d3db08cd6f0c` |
| `eval_suite/core_behavior_eval_cases.yaml` | `86ffff5` | `041cf6465ced3bb1373876667b399d3cacfcb8ac50bfa6cf4b471c09c0ce546b` | Unconfirmed | `cb3611b9db19d14db4299e4da9e7a292b8adfc4eea3720903e750df9a52ddd83` |
| `eval_suite/eval_manifest.yaml` | `86ffff5` | `fa82ff1dd0e3b2a379268c8b02f7eed55a9406f6ba58d090ec4cf99dfc5cfc45` | Unconfirmed | `1bc197ef48190c7f738970b5eab2352e435920ee8a126fab88a990a1136329c7` |
| `optional_integrations/README.md` | `6e6ccbd` | `e7a93472fda88634485687deb29ec3546d748ec7ff54ad2cf5a0f642f9b406c5` | Unconfirmed | `9cceddcfc211cfe3112ab060147727bdeb16acc73b8c1fce996305b3faa6e317` |
| `secondary_memory_governance/context_index.yaml` | `86ffff5` | `011ec36de3df9ea4551bbfbdc0436726a4050d0e7f6d51233c63bd751f816759` | Unconfirmed | `3b15c289f51dcc90b3d2af254928afc78ee4563e6c19a73d5d6423e84a9689ba` |
| `tools/context_governance_helper.py` | `86ffff5` | `02f8bc40a217500a1453c889886ec6990cf0f9461167d37688131c700bc66d6c` | Unconfirmed | `8945cef81730167575dc19f83bf0aed5bbe8d54448ed75c876fec734f65263e2` |
| `tools/documentation_harness.py` | `8fb02b9` | `0f5d9c79cc41b5827a19ba1d02ce542c4ec743cdba910058dae2780a68a905ee` | Unconfirmed | `2bb01ad3a5b2c5c6369e18d47f1fde7a47f33bfb5a66a12750ea54d10bc1ffa4` |

The new generator reads blob contents from the Git index or an explicit revision. The migration establishes provenance from that point onward. Historical releases retain their original manifests. [Verification workflow](../Agent%20Kit/kit/tools/README.md) · [Published release assets](https://github.com/Vellforzi/AI-assisted_System_Design_and_Agent_Memory_Kit/releases)
