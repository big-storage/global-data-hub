#!/usr/bin/env python3
"""Seed: Open-Source Software Licenses Cheat Sheet (verified 2026-12-22)."""
from _seedlib import write_dataset

CAL = "https://choosealicense.com/appendix/"
CAL_MIT = "https://choosealicense.com/licenses/mit/"
CAL_AP = "https://choosealicense.com/licenses/apache-2.0/"
CAL_GPL = "https://choosealicense.com/licenses/gpl-3.0/"
CAL_AGPL = "https://choosealicense.com/licenses/agpl-3.0/"
CAL_LGPL = "https://choosealicense.com/licenses/lgpl-3.0/"
CAL_BSD2 = "https://choosealicense.com/licenses/bsd-2-clause/"
CAL_BSD3 = "https://choosealicense.com/licenses/bsd-3-clause/"
CAL_ISC = "https://choosealicense.com/licenses/isc/"
CAL_MPL = "https://choosealicense.com/licenses/mpl-2.0/"
CAL_UNL = "https://choosealicense.com/licenses/unlicense/"
CAL_CC0 = "https://choosealicense.com/licenses/cc0-1.0/"
CAL_ZLIB = "https://choosealicense.com/licenses/zlib/"
ELV = "https://www.elastic.co/licensing/elastic-license/faq"
SSPL = "https://www.mongodb.com/legal/licensing/server-side-public-license/faq"
BSL = "https://mariadb.com/bsl11/"
FSL = "https://fsl.software/"

cols = [
    ("license", "License"), ("spdx_id", "SPDX ID"), ("osi_approved", "OSI-approved open source"),
    ("commercial_use", "Commercial use"), ("patent_grant", "Express patent grant"),
    ("copyleft_scope", "Copyleft scope"), ("disclose_source", "Must disclose source"),
    ("same_license", "Derivatives must use same license"), ("network_trigger", "Network use triggers obligations"),
]


def it(**k):
    return k


items = [
    it(id="mit", title="MIT License", category="Permissive", license="MIT License", spdx_id="MIT", osi_approved="Yes",
       commercial_use="Yes", patent_grant="No express grant", copyleft_scope="None (permissive)", disclose_source="No",
       same_license="No", network_trigger="No",
       key_value="Permissive · commercial OK · keep copyright + license notice",
       summary="The default permissive license for small libraries and apps: do anything, just keep the copyright and permission notice.",
       details="Must include the original copyright notice and license text in all copies or substantial portions. No warranty, no liability. Does not contain an express patent grant (unlike Apache-2.0).",
       source_url=CAL_MIT),
    it(id="apache-2-0", title="Apache License 2.0", category="Permissive", license="Apache License 2.0", spdx_id="Apache-2.0", osi_approved="Yes",
       commercial_use="Yes", patent_grant="Yes (terminates if you file a patent suit)", copyleft_scope="None (permissive, file-level notice duties)",
       disclose_source="No", same_license="No (must state changes)", network_trigger="No",
       key_value="Permissive + patent grant + NOTICE file · state changes",
       summary="Permissive like MIT but adds an explicit patent license, a NOTICE file requirement and a requirement to state modified files.",
       details="Keep the copyright notice, license text and any NOTICE file; note changes in modified files. The patent grant terminates for anyone who files a patent lawsuit claiming the work infringes. Trademark rights are not granted. Liability and warranty disclaimed.",
       source_url=CAL_AP),
    it(id="bsd-2-clause", title="BSD 2-Clause 'Simplified' License", category="Permissive", license="BSD 2-Clause Simplified License", spdx_id="BSD-2-Clause", osi_approved="Yes",
       commercial_use="Yes", patent_grant="No express grant", copyleft_scope="None (permissive)", disclose_source="No",
       same_license="No", network_trigger="No",
       key_value="Permissive · keep copyright + license notice · no endorsement clause",
       summary="Near-identical to MIT in effect: redistribute in source or binary form with the copyright notice and disclaimer.",
       details="No endorsement clause (that is BSD-3-Clause). No express patent grant. Liability and warranty disclaimed.",
       source_url=CAL_BSD2),
    it(id="bsd-3-clause", title="BSD 3-Clause 'New/Revised' License", category="Permissive", license="BSD 3-Clause New or Revised License", spdx_id="BSD-3-Clause", osi_approved="Yes",
       commercial_use="Yes", patent_grant="No express grant", copyleft_scope="None (permissive)", disclose_source="No",
       same_license="No", network_trigger="No",
       key_value="Permissive + no-endorsement clause · keep notice",
       summary="BSD-2 plus a clause forbidding use of contributor names to endorse derived products.",
       details="Redistributions in binary form must reproduce the copyright notice, list of conditions and disclaimer. No express patent grant; no endorsement rights.",
       source_url=CAL_BSD3),
    it(id="isc", title="ISC License", category="Permissive", license="ISC License", spdx_id="ISC", osi_approved="Yes",
       commercial_use="Yes", patent_grant="No express grant", copyleft_scope="None (permissive)", disclose_source="No",
       same_license="No", network_trigger="No",
       key_value="Permissive (MIT/BSD-2 simplified) · keep notice",
       summary="Functionally equivalent to MIT/BSD-2 (it is the OpenBSD license): use, copy, modify and distribute freely with notice.",
       details="Copyright notice and permission notice must appear in all copies. No express patent grant. Warranty disclaimed.",
       source_url=CAL_ISC),
    it(id="zlib", title="zlib License", category="Permissive", license="zlib License", spdx_id="Zlib", osi_approved="Yes",
       commercial_use="Yes", patent_grant="No express grant", copyleft_scope="None (permissive)", disclose_source="No",
       same_license="No", network_trigger="No",
       key_value="Permissive · mark altered versions · no misrepresentation of origin",
       summary="Permissive license written for compression libraries: keep the notice, do not misrepresent the origin, mark altered versions.",
       details="Requires that altered source versions be plainly marked as such and that the origin not be misrepresented. Binary distributions must reproduce the notice in documentation.",
       source_url=CAL_ZLIB),
    it(id="mpl-2-0", title="Mozilla Public License 2.0", category="Weak copyleft", license="Mozilla Public License 2.0", spdx_id="MPL-2.0", osi_approved="Yes",
       commercial_use="Yes", patent_grant="Yes", copyleft_scope="File-level weak copyleft", disclose_source="Yes (MPL-covered files when distributed)",
       same_license="Yes (modified MPL files)", network_trigger="No",
       key_value="File-level copyleft · modified MPL files stay MPL · larger work can be proprietary",
       summary="A middle path: share changes to MPL-licensed files but combine them with proprietary code in a larger work.",
       details="When distributing, source code of MPL-licensed files (including your modifications to them) must be made available under MPL-2.0. A Larger Work may be licensed differently as long as MPL files stay MPL. Includes a patent grant; no network-use trigger like AGPL.",
       source_url=CAL_MPL),
    it(id="lgpl-3-0", title="GNU Lesser General Public License v3.0", category="Weak copyleft", license="GNU Lesser General Public License v3.0", spdx_id="LGPL-3.0", osi_approved="Yes",
       commercial_use="Yes", patent_grant="Yes", copyleft_scope="Library-level weak copyleft", disclose_source="Yes (for the LGPL library)",
       same_license="Yes (the library)", network_trigger="No",
       key_value="Library copyleft · link from proprietary code if relinking is possible",
       summary="Lets proprietary applications link to the library; changes to the library itself must be shared under LGPL.",
       details="If you modify and distribute the LGPL library, its source must be released under LGPL and users must be able to relink with a modified version. The application using the library as a separate module can stay proprietary. Based on GPL v3 terms.",
       source_url=CAL_LGPL),
    it(id="gpl-3-0", title="GNU General Public License v3.0", category="Strong copyleft", license="GNU General Public License v3.0", spdx_id="GPL-3.0", osi_approved="Yes",
       commercial_use="Yes", patent_grant="Yes", copyleft_scope="Strong copyleft (whole derived work on distribution)", disclose_source="Yes (when distributed)",
       same_license="Yes", network_trigger="No",
       key_value="Strong copyleft · distribute binaries → must offer complete corresponding source under GPL-3.0",
       summary="If you distribute software derived from GPL code, the whole work must be licensed under GPL-3.0 and its source offered.",
       details="The obligation is triggered by distribution (not by private use or mere use over a network). Patents are licensed; anti-tivoization terms require install information for user products. Disclose source and state changes.",
       source_url=CAL_GPL),
    it(id="agpl-3-0", title="GNU Affero General Public License v3.0", category="Strong copyleft (network)", license="GNU Affero General Public License v3.0", spdx_id="AGPL-3.0", osi_approved="Yes",
       commercial_use="Yes", patent_grant="Yes", copyleft_scope="Strong copyleft", disclose_source="Yes (on distribution or network use)",
       same_license="Yes", network_trigger="Yes",
       key_value="GPL-3.0 + section 13: offering it over a network counts as distribution → share source",
       summary="GPL-3.0 plus a network clause: if you run modified code as a network service, users must be able to get its source.",
       details="Section 13 requires that users interacting with the program remotely be offered the Corresponding Source. This closes the 'SaaS loophole' in GPL — a common reason companies avoid AGPL for hosted products.",
       source_url=CAL_AGPL),
    it(id="unlicense", title="The Unlicense", category="Public domain dedication", license="The Unlicense", spdx_id="Unlicense", osi_approved="Yes",
       commercial_use="Yes", patent_grant="No (waives copyright; no express patent grant)", copyleft_scope="None (public domain dedication)",
       disclose_source="No", same_license="No", network_trigger="No",
       key_value="Public-domain style dedication · no conditions",
       summary="A dedication of the work to the public domain with an MIT-like fallback license where dedication is not possible.",
       details="No attribution or notice requirement. In jurisdictions that do not allow copyright waiver it acts as an unrestricted license. Patent rights are not explicitly addressed.",
       source_url=CAL_UNL),
    it(id="cc0-1-0", title="Creative Commons Zero v1.0 Universal (CC0)", category="Public domain dedication", license="Creative Commons Zero v1.0 Universal", spdx_id="CC0-1.0", osi_approved="No (public-domain dedication, FSF free)",
       commercial_use="Yes", patent_grant="No (explicitly does not grant patent rights)", copyleft_scope="None (public domain dedication)",
       disclose_source="No", same_license="No", network_trigger="No",
       key_value="Public-domain dedication for content and data · no conditions · no patent grant",
       summary="The usual choice for dedicating data or documentation to the public domain; waives copyright and related rights as far as law allows.",
       details="Choose a License lists it as not granting patent or trademark rights. Widely used for datasets (including this site's CC BY 4.0 is different — CC0 has no attribution requirement).",
       source_url=CAL_CC0),
    it(id="elastic-2-0", title="Elastic License 2.0 (ELv2) — source-available", category="Source-available", license="Elastic License 2.0", spdx_id="Elastic-2.0", osi_approved="No",
       commercial_use="Yes — except offering it to third parties as a hosted or managed service",
       patent_grant="Yes (ends if you claim the software infringes a patent)", copyleft_scope="None — usage restrictions instead",
       disclose_source="No", same_license="No", network_trigger="Restriction (no hosted/managed service)",
       key_value="Source-available · free use/modify/redistribute · no managed-service offering · keep notices",
       summary="Elastic's source-available license: use, modify and redistribute freely, with three limits — no managed service, no license-key workaround, keep notices.",
       details="You may not provide the software to third parties as a hosted or managed service giving access to a substantial set of its features; may not circumvent license-key functionality; may not remove licensing/copyright notices. Using Elasticsearch inside your own SaaS is allowed per Elastic's FAQ. Not OSI-approved and has no conversion date.",
       source_url=ELV),
    it(id="sspl-1-0", title="Server Side Public License v1 (SSPL-1.0) — source-available", category="Source-available", license="Server Side Public License v1", spdx_id="SSPL-1.0", osi_approved="No",
       commercial_use="Yes — offering it as a service requires releasing the Service Source Code",
       patent_grant="Yes (based on GPL v3 with added section 13)", copyleft_scope="Strong copyleft, network-triggered",
       disclose_source="Yes — Service Source Code when offered as a service", same_license="Yes", network_trigger="Yes",
       key_value="GPL-3.0-based + section 13: offering as a service → release the whole service stack source under SSPL",
       summary="MongoDB's license: anyone offering the program's functionality to third parties as a service must release the Service Source Code for the whole hosting stack.",
       details="Service Source Code covers management, user interface, APIs, automation, monitoring, backup, storage and hosting software used to provide the service. MongoDB says there is no copyleft condition for other SaaS applications that merely use MongoDB as a database. OSI rejected it; not open source by the OSI definition.",
       source_url=SSPL),
    it(id="busl-1-1", title="Business Source License 1.1 (BUSL-1.1) — source-available", category="Source-available", license="Business Source License 1.1", spdx_id="BUSL-1.1", osi_approved="No",
       commercial_use="Non-production use; production only as the licensor's Additional Use Grant allows",
       patent_grant="See the Change License (usually GPL-2.0+ compatible)", copyleft_scope="Time-delayed: each version converts to a Change License on the Change Date (at most 4 years)",
       disclose_source="No", same_license="No (until conversion)", network_trigger="No",
       key_value="Not open source · production use restricted by licensor's Additional Use Grant · converts to an open license by 4 years at latest",
       summary="A per-version timed license: source is public, production use is limited by the licensor's Additional Use Grant, and each version converts to an open-source license by its Change Date.",
       details="The Change Date is the earlier of the stated date or the fourth anniversary of first public release; the Change License must be GPL-2.0-or-later or compatible. Terraform 1.6.0's Additional Use Grant bars offering it to third parties on a hosted or embedded basis competitive with HashiCorp products, with Change Date 4 years from publication and Change License MPL 2.0. Terms differ per project.",
       source_url=BSL),
    it(id="fsl-1-1", title="Functional Source License 1.1 (FSL) — source-available", category="Source-available", license="Functional Source License 1.1", spdx_id="FSL-1.1-ALv2 / FSL-1.1-MIT", osi_approved="No",
       commercial_use="Yes, except in a competing commercial offering",
       patent_grant="See the Change License", copyleft_scope="Time-delayed: converts to Apache 2.0 or MIT after two years",
       disclose_source="No", same_license="No (until conversion)", network_trigger="No",
       key_value="Source-available · no competing use · converts to Apache-2.0 or MIT after 2 years",
       summary="Sentry's time-limited license: use it freely except to build a competing product, then it becomes Apache-2.0 or MIT after two years.",
       details="Two variants exist (FSL-1.1-ALv2 and FSL-1.1-MIT). Not OSI-approved. Good for APIs and tools where a short competitive-protection window is wanted.",
       source_url=FSL),
]

write_dataset(
    slug="oss-licenses-summary",
    title="Open-Source Licenses Cheat Sheet — MIT, Apache-2.0, GPL-3.0, AGPL, BSD, MPL, LGPL & Source-Available (2026)",
    short_title="Open-Source Licenses",
    description=("What each open-source license lets you do and what it makes you disclose: MIT, Apache-2.0, BSD-2/3-Clause, ISC, zlib, MPL-2.0, LGPL-3.0, GPL-3.0, AGPL-3.0, Unlicense and CC0 — plus the source-available licenses Elastic-2.0, SSPL-1.0, BUSL-1.1 and FSL-1.1. Commercial use, patent grants, copyleft scope, source-disclosure duties and the network trigger, checked against Choose a License and license FAQs on 2026-12-22."),
    category_group="AI & Developer Infrastructure",
    keywords=["open source license comparison", "MIT vs Apache 2.0", "GPL vs AGPL", "BSD license", "MPL 2.0", "LGPL", "source available license", "BUSL SSPL Elastic license"],
    sources=[
        ("Choose a License — Appendix (license conditions table)", CAL), ("MIT License", CAL_MIT), ("Apache License 2.0", CAL_AP),
        ("GNU GPL v3.0", CAL_GPL), ("GNU AGPL v3.0", CAL_AGPL), ("GNU LGPL v3.0", CAL_LGPL),
        ("BSD 2-Clause", CAL_BSD2), ("BSD 3-Clause", CAL_BSD3), ("ISC License", CAL_ISC), ("MPL 2.0", CAL_MPL),
        ("Unlicense", CAL_UNL), ("CC0 1.0", CAL_CC0), ("zlib License", CAL_ZLIB),
        ("Elastic License 2.0 FAQ", ELV), ("MongoDB SSPL FAQ", SSPL), ("Business Source License 1.1", BSL), ("Functional Source License", FSL),
    ],
    faqs=[
        ("What is the main difference between MIT and Apache-2.0?",
         "Both are permissive and allow commercial use, modification and redistribution with attribution. Apache-2.0 adds an express patent license (which terminates if you sue over patents), requires you to keep a NOTICE file and state changes to files, and explicitly excludes trademark rights. MIT is shorter and has no express patent grant."),
        ("What does GPL-3.0 require that AGPL-3.0 adds?",
         "Both require that modified versions distributed to others be licensed under the same license with source code available. AGPL-3.0 adds section 13: offering the software's functionality over a network counts as distribution, so users of a hosted service must be offered the corresponding source."),
        ("Can I use GPL or AGPL code in a commercial product?",
         "Yes — all open-source licenses listed here allow commercial use. The obligation is disclosure/copyleft: with GPL-3.0, distributing a derived work requires releasing its source under GPL-3.0; with AGPL-3.0 that also applies when you provide it as a network service. LGPL-3.0 lets a proprietary application link to the library if users can relink. Private internal use does not trigger copyleft."),
        ("Are Elastic License 2.0, SSPL, BUSL and FSL open source?",
         "No. They are source-available licenses that fail the Open Source Definition (they restrict fields of endeavour or hosting). Elastic-2.0: no hosted/managed service, no license-key workaround, keep notices. SSPL-1.0: offering it as a service requires releasing the Service Source Code for the whole hosting stack. BUSL-1.1: production use limited by the licensor's Additional Use Grant, converts to an open license by 4 years at most. FSL-1.1: no competing offering, converts to Apache-2.0 or MIT after two years."),
        ("Which license should I pick for a new open-source project?",
         "For libraries and apps, MIT or Apache-2.0 are the simplest (Apache-2.0 if you want a patent grant and NOTICE handling). For content or data, CC0 (public domain) or CC BY 4.0 (attribution) are common. For libraries used by proprietary software where you want changes shared, LGPL-3.0 or MPL-2.0 (file-level) are the usual middle ground. Use GPL-3.0/AGPL-3.0 if your intent is strong copyleft."),
    ],
    columns=cols,
    items=items,
)
