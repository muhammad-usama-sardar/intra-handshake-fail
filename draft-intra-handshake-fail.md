---
title: "Early Attestation Ecosystem Considered Very Harmful (CVE-2026-100833, CVE-2026-100835, CVE-2026-108265, CVE-2026-112377, CVE-2026-119344, CVE-2026-92701, CVE-2026-92702, CVE-2026-108362, CVE-2026-109359, CVE-2026-33697, CVE-2026-108361 and others)"
abbrev: "Early Attestation Considered Harmful"
category: info

docname: draft-intra-handshake-fail-latest
submissiontype: IETF  # also: "independent", "editorial", "IAB", or "IRTF"
number:
date:
consensus: false
v: 3
# area: AREA
workgroup: SEAT
keyword:
 - AI agents
 - Intra-handshake attestation
 - Early attestation
 - CVE-2026-33697
 - CVE-2026-92701
 - CVE-2026-92702
 - CVE-2026-100833
 - CVE-2026-100835
venue:
#  group: WG
#  type: Working Group
#  mail: WG@example.com
#  arch: https://example.com/WG
  github: "muhammad-usama-sardar/intra-handshake-fail"
  latest: "https://muhammad-usama-sardar.github.io/intra-handshake-fail/draft-intra-handshake-fail.html"

author:
 -
    fullname: "Muhammad Usama Sardar"
    organization: Global Alliance for Genomics and Health
    abbrev: GA4GH
    email: muhammad_usama.sardar@tu-dresden.de
 -
    fullname: "Viacheslav Dubeyko"
    organization: CoreWeave
    email: "slava@dubeyko.com"
 -
    fullname: "Jean-Marie Jacquet"
    organization: University of Namur
    city: Namur
    country: Belgium
    email: "jean-marie.jacquet@unamur.be"
 -
    fullname: "Songbo Bu"
    organization: Stevens Institute of Technology
    city: New York
    country: USA
    email: "bluedognull@gmail.com"
 -
    fullname: "Chengxin Huang"
    organization: Independent
    email: "aurestarnull@gmail.com"
 -
    fullname: "Haowen Song"
    organization: Shanghai Guan An Information Technology Co., Ltd.
    country: China
    email: "havan12050544@gmail.com"
 -
    fullname: "Kaya Ercihan"
    organization: Switch
    city: Zurich
    country: Switzerland
    email: "kaya.ercihan@switch.ch"
 -
    fullname: "Dr Kubilay Ahmet Küçük"
    ins: Dr. K. A. Küçük
    organization: DPhil Oxford University
    email: "dr.kucuk@oxfordalumni.org"
 -
    fullname: "Blake Morrison"
    organization: Alter Meridian Pty Ltd
    email: blake@truealter.com
 -
    fullname: "Sylvain Bellemare"
    organization: Sureshot Labs
    country: Japan
    email: "sbellem@gmail.com"
 -
    fullname: "Eva C. M. Willems"
    ins: E. C. M. Willems
    organization: Independent
    country: Netherlands
    email: "evac.m.willems@proton.me"
 -
    fullname: "Justin DESSENNES SAINTEN"
    organization: Independent Corporate Risk Consultant
    city: Paris
    country: France
    email: "dessennes_sainten@msn.com"
 -
    fullname: "Massimiliano Brighindi"
    organization: PHI-OMEGA
    city: San Benedetto del Tronto
    country: Italy
    email: "phiomega.runtime@gmail.com"
 -
    fullname: "Mikerah Quintyne-Collins"
    organization: HashCloak Inc and Stoffel Labs Inc
    country: Canada
    email: "mikerah@hashcloak.com"
 -
    fullname: "Iman Schrock"
    organization: EMILIA Protocol, Inc.
    email: "team@emiliaprotocol.ai"
 -
    fullname: "Islam Aboubakarov"
    organization: Independent
    country: France
    email: "islamaboubakarov@yahoo.com"
 -
    fullname: "Ammara Gul"
    organization: Birmingham City University
    country: UK
    email: "ammara.gul@bcu.ac.uk"
 -
    fullname: "Venkat Malladi"
    organization: Verily
    city: Dallas, TX
    country: United States of America
    code: 75019
    email: vmalladi@verily.com
 -
    fullname: "Adithya Dinesh"
    organization: StarkWare
    email: "adithya@starkware.co"
 -
    fullname: "Ruth Jo. Scheier"
    organization: "Global Brain"
    country: Switzerland
    email: "jo.scheier.rjs@gmail.com"
 -
    fullname: "Pavan Kumar Dubasi"
    organization: LASR Labs
    email: "pavan.dubasi2024@gmail.com"
 -
    fullname: "Xinghua Zhao"
    organization: "SynomosAI"
    email: "zhaoxinghua09@gmail.com"
 -
    fullname: "Tinhinane Chekrouba"
    organization: Independent
    email: "t_chekrouba@estin.dz"
 -
    fullname: "Melihcan Kara"
    organization: Ankara Yildirim Beyazit University
    city: Ankara
    country: TR
    code: "06000"
    email: "melihcankara26@aybu.edu.tr"
 -
    fullname: "Chris Leal"
    organization: Proofable
    email: "chris@proofable.me"
 -
    fullname: "Greggory Don Butler"
    organization: TA-14 Authority Governance Institution
    email: "ta14admissibleexecution@gmail.com"
 -
    fullname: "Kyle June"
    organization: Udibo
    email: "kyle@udibo.com"
 -
    fullname: "Jason Wang"
    organization: Ond
    country: Canada
    email: "jw@ond.cc"

normative:
  Intra-handshake.fail:
    title: "Intra-handshake.fail (CVE-2026-33697): High-severity CVE in Attested TLS"
    date: June 2026,
    target: https://www.researchgate.net/publication/408219182_Intra-handshakefail_CVE-2026-33697_High-severity_CVE_in_Attested_TLS
    author:
      - ins: M. U. Sardar
      - ins: V. Dubeyko
      - ins: J-M. Jacquet
  Intra-handshake.fail-repo:
    title: "Intra-handshake.fail (CVE-2026-33697): High-severity CVE in Attested TLS"
    date: July 2026,
    target: https://github.com/muhammad-usama-sardar/intra-handshake.fail
    author:
      - ins: M. U. Sardar
      - ins: V. Dubeyko
      - ins: J-M. Jacquet
  Intra-handshake.fail.DOI: DOI.10.1007/978-3-032-38692-2_6
  CVE-2026-33697:
     author:
        org: CVE
     title: CoCoS attested TLS is vulnerable to relay attacks via extracted ephemeral TLS keys
     target: https://www.cve.org/CVERecord?id=CVE-2026-33697
     date: 26 March 2026
  EUVD-2026-16488:
     author:
        org: ENISA
     title: CoCoS attested TLS is vulnerable to relay attacks via extracted ephemeral TLS keys
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-16488
     date: 26 March 2026
  CVE-2026-92701:
     author:
        org: CVE
     title: Cocos AI Intra-handshake attested TLS implementation is vulnerable to session-misbinding attacks for Intel TDX verifier path
     target: https://www.cve.org/CVERecord?id=CVE-2026-92701
     date: 18 Sept 2026
  CVE-2026-92702:
     author:
        org: CVE
     title: Cocos AI Intra-handshake attested TLS implementation can accept Evidence with nil, empty, or omitted reportData in the AMD SEV-SNP path
     target: https://www.cve.org/CVERecord?id=CVE-2026-92702
     date: 18 Sept 2026
  CVE-2026-108265:
     author:
        org: CVE
     title: CVE-2026-108265
     target: https://www.cve.org/CVERecord?id=CVE-2026-108265
     date: 9 Oct 2026
  CVE-2026-108266:
     author:
        org: CVE
     title: CVE-2026-108266
     target: https://www.cve.org/CVERecord?id=CVE-2026-108266
     date: 9 Oct 2026
  CVE-2026-108267:
     author:
        org: CVE
     title: CVE-2026-108267
     target: https://www.cve.org/CVERecord?id=CVE-2026-108267
     date: 9 Oct 2026
  CVE-2026-108268:
     author:
        org: CVE
     title: CVE-2026-108268
     target: https://www.cve.org/CVERecord?id=CVE-2026-108268
     date: 9 Oct 2026
  CVE-2026-108269:
     author:
        org: CVE
     title: CVE-2026-108269
     target: https://www.cve.org/CVERecord?id=CVE-2026-108269
     date: 9 Oct 2026
  EUVD-2026-83194:
     author:
        org: ENISA
     title: EUVD-2026-83194
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-83194
     date: 18 Sept 2026
  EUVD-2026-83192:
     author:
        org: ENISA
     title: EUVD-2026-83192
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-83192
     date: 18 Sept 2026
  GHSA-Cocos-AI:
    title: "CoCoS attested TLS is vulnerable to relay attacks via extracted ephemeral TLS keys"
    date: 23 March 2026
    target: https://github.com/ultravioletrs/cocos/security/advisories/GHSA-vfgg-mvxx-mgg7
    author:
      - ins: Ultraviolet Cocos AI
  GHSA-Cocos-AI2:
    title: "Cocos AI intra-handshake attested TLS implementation is vulnerable to session-misbinding attacks for Intel TDX verifier path"
    date: 16 August 2026
    target: https://github.com/ultravioletrs/cocos/security/advisories/GHSA-4px3-wj2x-xx47
    author:
      - ins: Ultraviolet Cocos AI
  GHSA-Cocos-AI3:
    title: "Cocos AI intra-handshake attested TLS implementation can accept Evidence with nil, empty, or omitted reportData in the AMD SEV-SNP path"
    date: 16 August 2026
    target: https://github.com/ultravioletrs/cocos/security/advisories/GHSA-4r6g-mp48-j2rw
    author:
      - ins: Ultraviolet Cocos AI
  GHSA-Edgeless-Systems:
    title: "Remote attestation is susceptible to relay attacks"
    date: July 2026
    target: https://github.com/edgelesssys/contrast/security/advisories/GHSA-hjgc-jc5v-fw7h
    author:
      - ins: Edgeless Systems
  GHSA-Edgeless-Systems2:
    title: "Generated policies don't detect all image substitutions"
    date: August 2026
    target: https://github.com/edgelesssys/contrast/security/advisories/GHSA-m2qg-wrxv-h898
    author:
      - ins: Edgeless Systems
  GHSA-Edgeless-Systems3:
    title: "Existing Mesh CA key can cross manifest boundaries during Contrast peer recovery"
    date: September 2026
    target: https://github.com/edgelesssys/contrast/security/advisories/GHSA-rxcv-p3px-m3c3
    author:
      - ins: Edgeless Systems
  GHSA-Edgeless-Systems4:
    title: "Node installer leaves the host containerd configuration world-writable (0666), allowing local privilege escalation"
    date: 24 September 2026
    target: https://github.com/edgelesssys/contrast/security/advisories/GHSA-376m-h37w-4rvq
    author:
      - ins: Edgeless Systems
  GHSA-Edgeless-Systems5:
    title: "Contrast before 1.16.0 is susceptible to remote attestation relay attacks"
    date: September 2026
    target: https://github.com/advisories/GHSA-jw33-f4wc-8736
    author:
      - ins: Edgeless Systems
  GHSA-Edgeless-Systems7:
    title: "Non-deterministic registry configuration selection between domain and wildcard"
    date: 8 October 2026
    target: https://github.com/edgelesssys/contrast/security/advisories/GHSA-w4p9-c7h8-jvgr
    author:
      - ins: Edgeless Systems
  GHSA-Edgeless-Systems8:
    title: "Guest kernel is vulnerable to a use-after-free in IPv4 TCP connection setup"
    date: 6 November 2026
    target: https://github.com/edgelesssys/contrast/security/advisories/GHSA-9hr2-pqx6-wgh3
    author:
      - ins: Edgeless Systems
  GHSA-Edgeless-Systems9:
    title: "Guest mounts and activates partitions the host appends to the root disk"
    date: 20 November 2026
    target: https://github.com/edgelesssys/contrast/security/advisories/GHSA-7p6m-2ccv-jv97
    author:
      - ins: Edgeless Systems
  SEAT-vulnerability-report:
    title: "Relay Attacks in Intra-handshake Attestation for Confidential Agentic AI Systems"
    date: 11 Jan 2026,
    target: https://mailarchive.ietf.org/arch/msg/seat/x3eQxFjQFJLceae6l4_NgXnmsDY/
    author:
      - ins: M. U. Sardar
  GHSA-Privasys-rustls:
    title: "Privasys RA-TLS challenge mode did not bind attestation evidence to the TLS session"
    date: 3 September 2026
    target: https://github.com/Privasys/rustls/security/advisories/GHSA-j6qv-435v-r492
    author:
      - ins: Privasys
  GHSA-Privasys-go:
    title: "Privasys Go fork: RA-TLS challenge mode did not bind attestation evidence to the TLS session"
    date: 3 September 2026
    target: https://github.com/Privasys/go/security/advisories/GHSA-7jfw-53rm-phh2
    author:
      - ins: Privasys
  GHSA-Privasys-eov:
    title: "enclave-os-virtual: RA-TLS challenge certificates were not bound to the TLS session"
    date: 3 September 2026
    target: https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-p5fp-g94g-g9m9
    author:
      - ins: Privasys
  GHSA-Privasys-eom:
    title: "enclave-os-mini: RA-TLS challenge certificates were not bound to the TLS session"
    date: 3 September 2026
    target: https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-49qm-4pj3-w2c6
    author:
      - ins: Privasys
  GHSA-Privasys-rtc:
    title: "ra-tls-clients: RA-TLS challenge verifier accepted quotes not bound to the TLS session"
    date: 3 September 2026
    target: https://github.com/Privasys/ra-tls-clients/security/advisories/GHSA-5qrc-v874-mxvx
    author:
      - ins: Privasys
  GHSA-Privasys-rtc-da:
    title: "Privasys Intra-handshake attested TLS implementation is vulnerable to Diversion Attacks"
    date: 6 September 2026
    target: https://github.com/Privasys/ra-tls-clients/security/advisories/GHSA-pj2x-5wqv-fh57
    author:
      - ins: Privasys
  GHSA-Privasys-rtc-tcu:
    title: "Privasys Intra-handshake attested TLS implementation is vulnerable to TOCTOU Attacks"
    date: 6 September 2026
    target: https://github.com/Privasys/ra-tls-clients/security/advisories/GHSA-gg8q-mfhh-wrrc
    author:
      - ins: Privasys
  GHSA-Cocos-AI4:
    title: "Cocos Intra-handshake attested TLS implementation is vulnerable to Diversion Attacks"
    date: 25 September 2026
    target: https://github.com/ultravioletrs/cocos/security/advisories/GHSA-v5m8-5wxc-vjgp
    author:
      - ins: Ultraviolet Cocos AI
  GHSA-Cocos-AI5:
    title: "Cocos AI Intra-handshake attested TLS implementation is vulnerable to TOCTOU Attacks"
    date: 25 September 2026
    target: https://github.com/ultravioletrs/cocos/security/advisories/GHSA-ghwv-vrp2-2975
    author:
      - ins: Ultraviolet Cocos AI
  ID-Crisis: DOI.10.1145/3779208.3785387
  ID-Crisis-repo:
    title: "Identity Crisis in Confidential Computing: Formal Analysis of Attested TLS"
    date: November 2025,
    target: https://github.com/CCC-Attestation/formal-spec-id-crisis
    author:
      - ins: M. U. Sardar
      - ins: M. Moustafa
      - ins: T. Aura
  refTLS: DOI.10.1109/SP.2017.26
  TLS-RA:
    title: "Separate but together: integrating remote attestation into TLS"
    date: July 2025,
    target: https://www.usenix.org/conference/atc25/presentation/weinhold
    author:
      - ins: Carsten Weinhold
      - ins: M. U. Sardar
      - ins: Ionuț Mihalcea
      - ins: Yogesh Deshpande
      - ins: Hannes Tschofenig
      - ins: Yaron Sheffer
      - ins: Thomas Fossati
      - ins: Michael Roitzsch
  CSA-eBPF:
    title: "MITRE's New Framework: Securing the eBPF Layer Your AI Depends On"
    date: 9 September 2026
    target: https://cloudsecurityalliance.org/blog/2026/09/09/mitre-s-new-framework-securing-the-ebpf-layer-your-ai-depends-on
    author:
      - ins: Cloud Security Alliance
  MITRE-Continuous-Attestation:
    title: "Framework for Continuous Remote Attestation"
    date: 16 July 2026
    target: https://www.mitre.org/news-insights/publication/framework-continuous-remote-attestation
    author:
      - ins: MITRE's Confidential Computing Layered Attestation Working Group
  EarlyAttestationBleed:
    title: "EarlyAttestationBleed: Three Critical-severity Vulnerabilities of CVSS ≥ 9.0 in Confidential Computing"
    date: 21 September 2026,
    target: https://www.researchgate.net/publication/414529199_EarlyAttestationBleed_Three_Critical-severity_Vulnerabilities_of_CVSS_90_in_Confidential_Computing
    author:
      - ins: M. U. Sardar
      - ins: Songbo Bu
  CVE-2026-100835:
     author:
        org: CVE
     title: Contrast before 1.16.0 Remote Attestation Relay Attack
     target: https://www.cve.org/CVERecord?id=CVE-2026-100835
     date: 27 Sept 2026
  EUVD-2026-87851:
     author:
        org: ENISA
     title: EUVD-2026-87851
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-87851
     date: 27 Sept 2026
  CVE-2026-100833:
     author:
        org: CVE
     title: Contrast before 1.23.1 Image Substitution via Policy Generation
     target: https://www.cve.org/CVERecord?id=CVE-2026-100833
     date: 27 Sept 2026
  GHSA-Edgeless-Systems6:
    title: "Contrast (edgelesssys/contrast) versions 1.14.0 before 1.23.1 generate runtime policies that fail to detect all container image substitutions."
    date: 27 Sept 2026
    target: https://github.com/advisories/GHSA-MJJ6-PX65-JQ92
    author:
      - ins: Edgeless Systems
  EUVD-2026-87853:
     author:
        org: ENISA
     title: EUVD-2026-87853
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-87853
     date: 27 Sept 2026
  CVE-2026-108362:
     author:
        org: CVE
     title: CVE-2026-108362
     target: https://www.cve.org/CVERecord?id=CVE-2026-108362
     date: 12 Oct 2026
  CVE-2026-108361:
     author:
        org: CVE
     title: CVE-2026-108361
     target: https://www.cve.org/CVERecord?id=CVE-2026-108361
     date: 12 Oct 2026
  CVE-2026-112377:
     author:
        org: CVE
     title: CVE-2026-112377
     target: https://www.cve.org/CVERecord?id=CVE-2026-112377
     date: 19 Oct 2026
  EUVD-2026-95996:
     author:
        org: ENISA
     title: EUVD-2026-95996
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-95996
     date: 9 Oct 2026
  EUVD-2026-95997:
     author:
        org: ENISA
     title: EUVD-2026-95997
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-95997
     date: 9 Oct 2026
  EUVD-2026-96017:
     author:
        org: ENISA
     title: EUVD-2026-96017
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-96017
     date: 9 Oct 2026
  EUVD-2026-96018:
     author:
        org: ENISA
     title: EUVD-2026-96018
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-96018
     date: 9 Oct 2026
  EUVD-2026-96019:
     author:
        org: ENISA
     title: EUVD-2026-96019
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-96019
     date: 9 Oct 2026
  EUVD-2026-97782:
     author:
        org: ENISA
     title: EUVD-2026-97782
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-97782
     date: 12 Oct 2026
  EUVD-2026-97781:
     author:
        org: ENISA
     title: EUVD-2026-97781
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-97781
     date: 12 Oct 2026
  EUVD-2026-104535:
     author:
        org: ENISA
     title: EUVD-2026-104535
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-104535
     date: 19 Oct 2026
  CVE-2026-119344:
     author:
        org: CVE
     title: CVE-2026-119344
     target: https://www.cve.org/CVERecord?id=CVE-2026-119344
     date: 2 Nov 2026
  CVE-2026-119345:
     author:
        org: CVE
     title: CVE-2026-119345
     target: https://www.cve.org/CVERecord?id=CVE-2026-119345
     date: 2 Nov 2026
  CVE-2026-129092:
     author:
        org: CVE
     title: CVE-2026-129092
     target: https://www.cve.org/CVERecord?id=CVE-2026-129092
     date: 13 Nov 2026
  CVE-2026-116197:
     author:
        org: CVE
     title: CVE-2026-116197
     target: https://www.cve.org/CVERecord?id=CVE-2026-116197
     date: 25 Nov 2026
  CVE-2026-98432:
     author:
        org: CVE
     title: CVE-2026-98432
     target: https://www.cve.org/CVERecord?id=CVE-2026-98432
     date: 15 Oct 2026
  CVE-2026-145606:
     author:
        org: CVE
     title: CVE-2026-145606
     target: https://www.cve.org/CVERecord?id=CVE-2026-145606
     date: 6 Dec 2026
  EarlyAttestationTschuess:
    title: "EarlyAttestationTschüss (EAT): 8+ Critical-Severity Vulnerabilities of CVSS 9.1 Resulting in End of Life of Early Attestation"
    date: November 2026,
    target: https://www.researchgate.net/publication/417343302_EarlyAttestationTschuss_EAT
    author:
      - ins: M. U. Sardar
      - ins: Songbo Bu
  GHSA-fg4x-3qwj-v2w5:
    title: "Early attestation implementation of Cocos AI leaked hardware-level Claims including hardware identities"
    date: 30 November 2026
    target: https://github.com/ultravioletrs/cocos/security/advisories/GHSA-fg4x-3qwj-v2w5
    author:
      - ins: Cocos AI
  AVD-2026-145829:
     author:
        org: CVE
     title: AVD-2026-145829
     date: 6 December 2026
     target: https://avd.aliyun.com/vuln/AVD-2026-145829
  GHSA-cfr4-mrfp-44px:
    title: "Edgeless Systems Contrast through 1.28.1 contains an attestation binding weakness in attested TLS that binds evidence to the TLS public key but not the handshake."
    date: 6 December 2026
    target: https://github.com/advisories/GHSA-cfr4-mrfp-44px
    author:
      - ins: GitHub
  EUVD-2026-139559:
     author:
        org: ENISA
     title: EUVD-2026-139559
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-139559
     date: 30 November 2026
  EUVD-2026-139561:
     author:
        org: ENISA
     title: EUVD-2026-139561
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-139561
     date: 30 November 2026
  EUVD-2026-139563:
     author:
        org: ENISA
     title: EUVD-2026-139563
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-139563
     date: 30 November 2026
  EUVD-2026-139564:
     author:
        org: ENISA
     title: EUVD-2026-139564
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-139564
     date: 30 November 2026
  EUVD-2026-139566:
     author:
        org: ENISA
     title: EUVD-2026-139566
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-139566
     date: 30 November 2026
  EUVD-2026-139567:
     author:
        org: ENISA
     title: EUVD-2026-139567
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-139567
     date: 30 November 2026
  EUVD-2026-139611:
     author:
        org: ENISA
     title: EUVD-2026-139611
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-139611
     date: 30 November 2026
  EUVD-2026-139616:
     author:
        org: ENISA
     title: EUVD-2026-139616
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-139616
     date: 30 November 2026
  EUVD-2026-139617:
     author:
        org: ENISA
     title: EUVD-2026-139617
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-139617
     date: 30 November 2026
  EUVD-2026-139620:
     author:
        org: ENISA
     title: EUVD-2026-139620
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-139620
     date: 30 November 2026
  EUVD-2026-117556:
     author:
        org: ENISA
     title: EUVD-2026-117556
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-117556
     date: 5 November 2026
  EUVD-2026-117558:
     author:
        org: ENISA
     title: EUVD-2026-117558
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-117558
     date: 5 November 2026
  EUVD-2026-125432:
     author:
        org: ENISA
     title: EUVD-2026-125432
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-125432
     date: 13 November 2026
  EUVD-2026-139562:
     author:
        org: ENISA
     title: EUVD-2026-139562
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-139562
     date: 30 November 2026
  EUVD-2026-139612:
     author:
        org: ENISA
     title: EUVD-2026-139612
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-139612
     date: 30 November 2026
  EUVD-2026-139614:
     author:
        org: ENISA
     title: EUVD-2026-139614
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-139614
     date: 30 November 2026
  EUVD-2026-97660:
     author:
        org: ENISA
     title: EUVD-2026-97660
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-97660
     date: 12 October 2026
  EUVD-2026-97661:
     author:
        org: ENISA
     title: EUVD-2026-97661
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-97661
     date: 12 October 2026
  EUVD-2026-167289:
     author:
        org: ENISA
     title: EUVD-2026-167289
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-167289
     date: 26 December 2026
  EUVD-2026-167336:
     author:
        org: ENISA
     title: EUVD-2026-167336
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-167336
     date: 26 December 2026
  EUVD-2026-167388:
     author:
        org: ENISA
     title: EUVD-2026-167388
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-167388
     date: 26 December 2026
  EUVD-2026-167390:
     author:
        org: ENISA
     title: EUVD-2026-167390
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-167390
     date: 26 December 2026
  EUVD-2026-167392:
     author:
        org: ENISA
     title: EUVD-2026-167392
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-167392
     date: 26 December 2026
  EUVD-2026-168896:
     author:
        org: ENISA
     title: EUVD-2026-168896
     target: https://euvd.enisa.europa.eu/enisa/EUVD-2026-168896
     date: 28 December 2026
  CVE-2026-151949:
     author:
        org: CVE
     title: CVE-2026-151949
     date: 26 December 2026
     target: https://www.cve.org/CVERecord?id=CVE-2026-151949
  CVE-2026-152000:
     author:
        org: CVE
     title: CVE-2026-152000
     date: 26 December 2026
     target: https://www.cve.org/CVERecord?id=CVE-2026-152000
  CVE-2026-152001:
     author:
        org: CVE
     title: CVE-2026-152001
     date: 28 December 2026
     target: https://www.cve.org/CVERecord?id=CVE-2026-152001
  CVE-2026-152002:
     author:
        org: CVE
     title: CVE-2026-152002
     date: 26 December 2026
     target: https://www.cve.org/CVERecord?id=CVE-2026-152002
  CVE-2026-152003:
     author:
        org: CVE
     title: CVE-2026-152003
     date: 26 December 2026
     target: https://www.cve.org/CVERecord?id=CVE-2026-152003
  CVE-2026-152004:
     author:
        org: CVE
     title: CVE-2026-152004
     date: 26 December 2026
     target: https://www.cve.org/CVERecord?id=CVE-2026-152004
  CVE-2026-109358:
     author:
        org: CVE
     title: CVE-2026-109358
     date: 12 October 2026
     target: https://www.cve.org/CVERecord?id=CVE-2026-109358
  CVE-2026-109359:
     author:
        org: CVE
     title: CVE-2026-109359
     date: 12 October 2026
     target: https://www.cve.org/CVERecord?id=CVE-2026-109359

informative:
  I-D.fossati-seat-early-attestation:
  I-D.fossati-seat-early-attestation-04:
  I-D.fossati-tls-attestation-06:
  I-D.fossati-tls-attestation-09:
  I-D.fossati-tls-attestation-10:
  I-D.ritz-seat-facts:
  I-D.morrison-acts-for-05:
  RFC8693:
  RFC9334:
  STARK:
    title: "Scalable, transparent, and post-quantum secure computational integrity"
    date: 2018
    target: https://eprint.iacr.org/2018/046
    author:
      - ins: E. Ben-Sasson
      - ins: I. Bentov
      - ins: Y. Horesh
      - ins: M. Riabzev
  I-D.fossati-seat-expat:
...

--- abstract

This Internet-Draft is a work-in-progress based on several research papers, such as {{ID-Crisis}}, {{Intra-handshake.fail}}, {{TLS-RA}}, {{EarlyAttestationBleed}}, {{EarlyAttestationTschuess}} (EAT), and some ongoing research.
As presented in {{EarlyAttestationTschuess}} (EAT), many major open-source early attestation implementations have declared end of life of early attestation, because of our responsibly disclosed vulnerabilities.
Privasys [declared end of life](https://github.com/Privasys/go/commit/91195564d435a374e45d485d39edbc6cf8235901) of early attestation in **Go**, archived the early attestation repo on 04.09, and moved to standard (post-handshake) attestation.
Privasys [declared end of life](https://github.com/Privasys/rustls/commit/c39f7107dffd710c5087b1885a71b4bb8ff2de31) of early attestation in **rustls**, archived the early attestation repo on 04.09, and moved to standard attestation.
Cocos AI [declared end of life](https://github.com/ultravioletrs/cocos/releases/tag/v0.9.0) of early attestation on 27.03, and moved to standard attestation.
Confidential Computing Consortium (CCC) Attestation Special Interest Group (SIG) [declared end of life](https://github.com/CCC-Attestation/attested-tls-poc/pull/60) of early attestation, and archived the repo on 22.07.
Moreover, authors of {{I-D.fossati-tls-attestation-10}} have [withdrawn their vulnerable draft](https://mailarchive.ietf.org/arch/msg/i-d-announce/4QeQmyBwZpZ69MRry4wGzkGyU0o/) because of our discovered vulnerabilities.
Finally, {{I-D.ritz-seat-facts}} has been archived.
This draft aims to provide technical details of these vulnerabilities.
Vulnerabilities include [CVE-2026-137018](https://www.cve.org/CVERecord?id=CVE-2026-137018) of CVSS 9.8, {{CVE-2026-100833}} of CVSS 9.6, {{CVE-2026-112377}} of CVSS 9.1, {{CVE-2026-108265}} of CVSS 9.1, {{CVE-2026-108266}} of CVSS 9.1, {{CVE-2026-108267}} of CVSS 9.1, {{CVE-2026-108268}} of CVSS 9.1, {{CVE-2026-108269}} of CVSS 9.1, {{CVE-2026-100835}} of CVSS 9.1, {{CVE-2026-92701}} of CVSS 9.1, {{CVE-2026-92702}} of CVSS 9.1, {{CVE-2026-108362}} of CVSS 9.1, {{CVE-2026-119344}} of CVSS 9.1, {{AVD-2026-145829}} of CVSS 9.1, [CVE-2026-137019](https://www.cve.org/CVERecord?id=CVE-2026-137019) of CVSS 9.1, {{CVE-2026-109359}} of CVSS 8.7, {{CVE-2026-109358}} of CVSS 8.5, {{CVE-2026-98432}} of CVSS 9.8, [CVE-2026-137021](https://www.cve.org/CVERecord?id=CVE-2026-137021) of CVSS 8.2, {{CVE-2026-145606}} of CVSS 9.2, [CVE-2026-137026](https://www.cve.org/CVERecord?id=CVE-2026-137026) of CVSS 7.7, {{CVE-2026-33697}} of CVSS 7.5, [CVE-2026-137024](https://www.cve.org/CVERecord?id=CVE-2026-137024) of CVSS 7.5, [CVE-2026-137025](https://www.cve.org/CVERecord?id=CVE-2026-137025) of CVSS 7.5, {{CVE-2026-151949}} of CVSS 7.5, {{CVE-2026-152000}} of CVSS 7.5, {{CVE-2026-152001}} of CVSS 7.5, [CVE-2026-137022](https://www.cve.org/CVERecord?id=CVE-2026-137022) of CVSS 7.4, {{CVE-2026-108361}} of CVSS 7.2, {{CVE-2026-119345}} of CVSS 7.2, {{CVE-2026-129092}} of CVSS 7.0, [CVE-2026-137020](https://www.cve.org/CVERecord?id=CVE-2026-137020) of CVSS 6.5,  {{CVE-2026-152004}} of CVSS 6.5, [CVE-2026-137023](https://www.cve.org/CVERecord?id=CVE-2026-137023) of CVSS 6.3, {{CVE-2026-152002}} of CVSS 5.5, [CVE-2026-137027](https://www.cve.org/CVERecord?id=CVE-2026-137027) of CVSS 5.3, [CVE-2026-137028](https://www.cve.org/CVERecord?id=CVE-2026-137028) of CVSS 4.4,  {{CVE-2026-152003}} of CVSS 4.3, {{CVE-2026-116197}} of CVSS 2.6, [CVE-2026-137030](https://www.cve.org/CVERecord?id=CVE-2026-137030) of CVSS 4.2, [CVE-2026-137029](https://www.cve.org/CVERecord?id=CVE-2026-137029) of CVSS 3.7 and 38 more expected CVEs in process against early attestation ecosystem in the process of getting CVE IDs, which provide substantial technical evidence of how the broader early attestation ecosystem, including {{I-D.fossati-tls-attestation-10}} and {{I-D.fossati-seat-early-attestation}}, fails in practice, even **without physical access** to the **desired** machine in our formal security analysis.
Moreover, since continuous attestation is generally required {{CSA-eBPF}} {{MITRE-Continuous-Attestation}}, early attestation adds **unnecessary complexity**.
The results are backed by the research {{ID-Crisis}}, {{Intra-handshake.fail}}, {{TLS-RA}}, {{EarlyAttestationBleed}}, {{EarlyAttestationTschuess}} and the artifacts {{ID-Crisis-repo}}, {{Intra-handshake.fail-repo}} in state-of-the-art formal analysis tool, ProVerif, under Apache-2.0 license for reproducibility, extensibility, and review, and have been acknowledged by many relevant stakeholders.
Currently, there are **two CVEs of CVSS 9.8, one CVE of CVSS 9.6, one CVE of CVSS 9.2, 13 CVEs of CVSS 9.1, one CVE of CVSS 8.7, one CVE of CVSS 8.5, one CVE of CVSS 8.2, one CVE of CVSS 7.7, six CVEs of CVSS 7.5, one CVE of CVSS 7.4, two CVEs of CVSS 7.2, one CVE of CVSS 7.0, two CVEs of CVSS 6.5, one CVE of CVSS 6.3, one CVE of CVSS 5.5, one CVE of CVSS 5.3, one CVE of CVSS 4.4, one CVE of CVSS 4.3, one CVE of CVSS 4.2, one CVE of CVSS 3.7, one CVE of CVSS 2.6, and 38 more expected CVEs in process against the broader early attestation covering all layers of the ecosystem up to the application**.
All published vulnerabilities are listed in a searchable [vulnerability framework](https://muhammad-usama-sardar.github.io/#vulnerabilities), with filters by vendor, root cause, and paper.
The research papers on these are currently either under submission or being prepared for submission.
The artifacts of these papers will be shared with the community under Apache-2.0 license for reproducibility, extensibility, and review.
Based on our work, as noted above, most implementations of early attestation have been archived, withdrawn, or moved to post-handshake attestation.
In our analysis {{Intra-handshake.fail-repo}}, {{ID-Crisis-repo}}, and {{EarlyAttestationTschuess}} (EAT) and based on discussions in the CCC Attestation SIG, IETF SEAT WG, IRTF UFMRG, IRTF CFRG, and several other forums, the two other implementations of early attestation using the binding mechanism proposed in the withdrawn {{I-D.fossati-tls-attestation-10}} remain vulnerable due to lack of binding to the underlying connection.
We recommend users of these implementations to carefully evaluate their systems and understand the risks.
If you are aware of any open-source implementation of early attestation that is not yet covered in this draft, please let us know to responsibly disclose the vulnerabilities to them.

--- middle

# Introduction
We first present the scope and executive summary of published GHSAs/CVEs against early attestation ecosystem and then an overview of the research works that led to those discoveries. The draft represents our current understanding. If you think something is not correct, please submit a minimal PR to fix the issue.

## Scope

The vulnerabilities cover the broader ecosystem, including but not limited to attestation, authentication, authorization, key storage, parsing and resource handling inside the runtime. Any vulnerability in the whole system, and not just attestation, breaks security of the overall system. The key take away is that early attestation adds unnecessary complexity to an already complex system. Separating handshake protocol and attestation, such as {{I-D.fossati-seat-expat}}, leads to a cleaner and secure design.

For each of the discovered vulnerability, we proposed mitigations or patches. Most vendors applied those patches. We do not assert patch status in production in this draft. The draft only asserts the vulnerabilities in the protocol specifications or implementation. Future versions may add patch information.

The draft presents the vulnerabilities at a relatively high level of abstraction. For fine technical details, please read the cited papers.

{::boilerplate bcp14-tagged}

## Executive Summary of Current Status

| Category | Total | Critical | High | Medium | Low |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **GHSAs Published** | **55** | 15 | 20 | 16 | 4 |
| **CVEs Published** | **41** | 17 | 14 | 8 | 2 |
| **CVEs in Process** | **38** | 4 | 17 | 17 | 0 |
{: title="Overall status of discovered vulnerabilities (AI-generated table)"}

## Vulnerability Framework

All published vulnerabilities covered in this draft are listed in a searchable [vulnerability framework](https://muhammad-usama-sardar.github.io/#vulnerabilities). It indexes CVE, GHSA, and EUVD identifiers, including CVE aliases on GHSA records, with the displayed advisory's CVSS score, affected product, finders, and links to the original advisory. An alias may have a different published CVSS score; consult the corresponding source. The catalog can be filtered by type, severity, root cause, paper, and vendor. Developers can use it to check whether an implementation they rely on is affected. Corrections and additions are welcome in its [repository](https://github.com/muhammad-usama-sardar/muhammad-usama-sardar.github.io).

## EarlyAttestationTschüss (EAT) Profiles

The paper {{EarlyAttestationTschuess}} summarizes the EAT profiles of major open-source early attestation providers:

| Affected Component | Archived | Migrated | Withdrawn | Still Vulnerable |
| :--- | :---: | :---: | :---: | :---: |
| Privasys rustls <= v0.2.0 | **Yes** | **Yes** | | |
| Privasys Go <= v0.3.0-go1.26.5 | **Yes** | **Yes** | | |
| Cocos AI <= v0.8.2 | | **Yes** | | |
| CCC Attestation SIG reference implementation | **Yes** | | | |
| draft-fossati-tls-attestation-10 | | | **Yes** | |
| **draft-fossati-seat-early-attestation-09** | | | | **No shared secrets in binder** |
{: title="EarlyAttestationTschüss (EAT) Profiles of Major Open-Source Early Attestation Providers"}

### Published GHSAs and CVEs

The table below presents the current status of published GHSAs and CVEs against implementations of early attestation with confirmed scores.
Severity is based on [NIST standard metrics](https://nvd.nist.gov/vuln-metrics/cvss), where 10.0 is the highest possible vulnerability score. **For TLS reference, Heartbleed was CVSS 7.5**.

| CVSS | Severity | Number of Published GHSAs | Number of Published CVEs |
|---|---|---|---|
| 9.0–10.0 | Critical | 1 | — |
| 9.8 | Critical | 1 | 2 |
| 9.6 | Critical | — | 1 |
| 9.4 | Critical | 1 | — |
| 9.2 | Critical | 2 | 1 |
| 9.1 | Critical | 10 | 13 |
| 8.7 | High | — | 1 |
| 8.5 | High | — | 1 |
| 8.3 | High | 1 | — |
| 8.1 | High | 1 | — |
| 8.2 | High | 3 | 1 |
| 7.9 | High | 1 | — |
| 7.8 | High | 2 | — |
| 7.7 | High | 2 | 1 |
| 7.6 | High | 1 | — |
| 7.5 | High | 5 | 6 |
| 7.4 | High | 4 | 1 |
| 7.2 | High | — | 2 |
| 7.0 | High | — | 1 |
| 6.9 | Medium | 3 | — |
| 6.5 | Medium | 3 | 2 |
| 6.3 | Medium | 3 | 1 |
| 5.9 | Medium | 2 | — |
| 5.5 | Medium | 1 | 1 |
| 5.3 | Medium | 1 | 1 |
| 4.4 | Medium | 1 | 1 |
| 4.3 | Medium | 1 | 1 |
| 4.2 | Medium | 1 | 1 |
| 3.7 | Low | 2 | 1 |
| 2.6 | Low | 1 | 1 |
| 2.3 | Low | 1 | — |
{: title="Published CVEs/GHSAs for intra-handshake (aka early) attestation (AI-generated table)"}

Note that within each column, the 9.0–10.0 row excludes entries listed separately with exact scores. Each record is counted once per column.

## Intra-handshake.fail
{{Intra-handshake.fail}} presents a general approach to analyze the intra-handshake (aka early) attestation proposals, regardless of whether they are within the scope of SEAT charter or not. From a security perspective, one of the key decision factors is the candidate binding mechanism. Some binding mechanisms are within scope of SEAT charter and others are not.

- The artifacts are available in {{Intra-handshake.fail-repo}} under Apache-2.0 license for reproducibility, extensibility, and further research.
- This work resulted in {{CVE-2026-33697}} of CVSS 7.5.

## ID-Crisis
A *complementary* paper {{ID-Crisis}} presents the identity crisis in pre- and intra-handshake attestation.

- The formal analysis is available in {{ID-Crisis-repo}} under Apache-2.0 license for reproducibility, extensibility, and further research.

## EarlyAttestationBleed
{{EarlyAttestationBleed}} presents a formal analysis together with regression tests of the broader attestation ecosystem and discovered three critical-severity vulnerabilities in implementations of early attestation:

- Ultraviolet Cocos AI in TDX path resulting in {{CVE-2026-92701}} of CVSS 9.1.
- Ultraviolet Cocos AI in AMD SEV-SNP path resulting in {{CVE-2026-92702}} of CVSS 9.1.
- Edgeless Systems Contrast (v1.14.0..v1.23.0) in policies resulting in {{GHSA-Edgeless-Systems2}} of CVSS 9.0-10.0 and {{CVE-2026-100833}} of CVSS v3.1 of 9.6.

### Architectural Flaws in Early Attestation

Sec. 7 of {{EarlyAttestationBleed}} presents four architectural flaws in early attestation:

- A malicious TLS client retrieves sensitive hardware-level and firmware-level information from the server’s Evidence before the server has authenticated the client.
- Early attestation can typically provide information about only boot-time Claims, since
most runtime Claims may not be available at the handshake time.
- Re-attestation requires post-handshake attestation. Early attestation thus adds unnecessary complexity.
- Early attestation results in high handshake latency, timeouts, and even failures.


## EarlyAttestationTschüss (EAT)

{{EarlyAttestationTschuess}} resulted in the following CVEs demonstrating relay and diversion attacks against early attestation implementations/deployments:

- {{CVE-2026-100835}} of CVSS 9.1 against Edgeless Systems Contrast < v1.16.0
- {{AVD-2026-145829}} of CVSS 9.1 against Edgeless Systems Contrast <= v1.28.1: see {{GHSA-cfr4-mrfp-44px}}
- {{CVE-2026-112377}} of CVSS 9.1 against CCC Attestation SIG
- {{CVE-2026-108362}} of CVSS 9.1 against Privasys
- {{CVE-2026-108265}} of CVSS 9.1 against Privasys
- {{CVE-2026-108266}} of CVSS 9.1 against Privasys
- {{CVE-2026-108267}} of CVSS 9.1 against Privasys
- {{CVE-2026-108268}} of CVSS 9.1 against Privasys
- {{CVE-2026-108269}} of CVSS 9.1 against Privasys
- {{CVE-2026-119344}} of CVSS 9.1 against Cocos AI

# Published GHSAs/CVEs
{: #sec-credits }

| GHSA/CVE | CVSS | Finders |
|---|---|---|
| {{GHSA-Cocos-AI}} | 7.8 | Muhammad Usama Sardar, Viacheslav Dubeyko, and Jean-Marie Jacquet |
| {{CVE-2026-33697}} | 7.5 | Muhammad Usama Sardar, Viacheslav Dubeyko, and Jean-Marie Jacquet |
| {{EUVD-2026-16488}} | 7.5 | Muhammad Usama Sardar, Viacheslav Dubeyko, and Jean-Marie Jacquet |
| {{GHSA-Edgeless-Systems}} | 7.4 | Muhammad Usama Sardar |
| {{GHSA-Cocos-AI2}} | 9.1 | Muhammad Usama Sardar and Songbo Bu |
| {{GHSA-Cocos-AI3}} | 9.1 | Muhammad Usama Sardar and Songbo Bu |
| {{GHSA-Edgeless-Systems2}} | 9.0-10.0 | Markus Rudy; independently by Songbo Bu and Muhammad Usama Sardar |
| {{GHSA-Privasys-rustls}} | 9.1 | Muhammad Usama Sardar, Viacheslav Dubeyko, Jean-Marie Jacquet, and Songbo Bu |
| {{GHSA-Privasys-go}} | 9.1 | Muhammad Usama Sardar, Viacheslav Dubeyko, Jean-Marie Jacquet, and Songbo Bu |
| {{GHSA-Privasys-eov}} | 9.1 | Muhammad Usama Sardar, Viacheslav Dubeyko, Jean-Marie Jacquet, and Songbo Bu |
| {{GHSA-Privasys-eom}} | 9.1 | Muhammad Usama Sardar, Viacheslav Dubeyko, Jean-Marie Jacquet, and Songbo Bu |
| {{GHSA-Privasys-rtc}} | 9.1 | Muhammad Usama Sardar, Viacheslav Dubeyko, Jean-Marie Jacquet, and Songbo Bu |
| {{GHSA-Privasys-rtc-da}} | 7.4 | Muhammad Usama Sardar |
| {{GHSA-Privasys-rtc-tcu}} | 6.3 | Muhammad Usama Sardar |
| {{CVE-2026-92701}} | 9.1 | Muhammad Usama Sardar and Songbo Bu |
| {{CVE-2026-92702}} | 9.1 | Muhammad Usama Sardar and Songbo Bu |
| {{EUVD-2026-83194}} | 9.1 | Muhammad Usama Sardar and Songbo Bu |
| {{EUVD-2026-83192}} | 9.1 | Muhammad Usama Sardar and Songbo Bu |
| [GHSA-322v-xwfj-63cm](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-322v-xwfj-63cm) | 9.8 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-m9p9-3hxp-4j6j](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-m9p9-3hxp-4j6j) | 9.1 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-ppc4-fg56-x397](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-ppc4-fg56-x397) | 6.5 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-6j47-3cm6-9cg6](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-6j47-3cm6-9cg6) | 8.2 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-4755-rh6c-694j](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-4755-rh6c-694j) | 7.4 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-6f8q-88mv-c8vr](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-6f8q-88mv-c8vr) | 6.3 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-qqq3-6c47-684v](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-qqq3-6c47-684v) | 7.5 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-xxr6-w252-4ggx](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-xxr6-w252-4ggx) | 7.5 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-fmrx-fjqw-37gp](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-fmrx-fjqw-37gp) | 7.7 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-f96w-jjf8-xpw3](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-f96w-jjf8-xpw3) | 5.3 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-fqrx-3wc2-4g49](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-fqrx-3wc2-4g49) | 4.4 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-mrgr-34cc-fcg8](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-mrgr-34cc-fcg8) | 3.7 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-wqf9-jfmm-f68v](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-wqf9-jfmm-f68v) | 4.2 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{GHSA-Edgeless-Systems3}} | 7.7 | Sebastian Jylanki |
| {{GHSA-Edgeless-Systems4}} | 7.8 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar  |
| {{GHSA-Cocos-AI4}} | 7.4 | Muhammad Usama Sardar |
| {{GHSA-Cocos-AI5}} | 6.3 | Muhammad Usama Sardar |
| {{GHSA-Edgeless-Systems6}} | 7.6 | Markus Rudy; independently by Songbo Bu and Muhammad Usama Sardar |
| {{CVE-2026-100833}} | 9.6 | Markus Rudy; independently by Songbo Bu and Muhammad Usama Sardar |
| {{EUVD-2026-87853}} | 8.6 | Markus Rudy; independently by Songbo Bu and Muhammad Usama Sardar |
| {{GHSA-Edgeless-Systems5}} | 9.1 | Muhammad Usama Sardar |
| {{CVE-2026-100835}} | 9.1 | Muhammad Usama Sardar |
| {{EUVD-2026-87851}} | 9.1 | Muhammad Usama Sardar |
| [GHSA-q46g-34w4-vhmp](https://github.com/veraison/services/security/advisories/GHSA-q46g-34w4-vhmp) | 7.5 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar; independently by XOR  |
| [GHSA-jj9v-7353-35cv](https://github.com/veraison/services/security/advisories/GHSA-jj9v-7353-35cv) | 7.5 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar; independently by XOR  |
| [GHSA-9rfg-55gm-hwvw](https://github.com/veraison/services/security/advisories/GHSA-9rfg-55gm-hwvw) | 7.5 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar  |
| [GHSA-ccfw-q8vr-cww3](https://github.com/veraison/services/security/advisories/GHSA-ccfw-q8vr-cww3) | 5.5 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar  |
| [GHSA-ffg7-hfjp-rj7v](https://github.com/veraison/services/security/advisories/GHSA-ffg7-hfjp-rj7v) | 6.5 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-cxxj-pvvx-6xcv](https://github.com/veraison/services/security/advisories/GHSA-cxxj-pvvx-6xcv) | 4.3 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-pv6g-4385-q8c8](https://github.com/veraison/services/security/advisories/GHSA-pv6g-4385-q8c8) | 6.5 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar  |
| {{CVE-2026-108265}} | 9.1 | Muhammad Usama Sardar, Viacheslav Dubeyko, Jean-Marie Jacquet, and Songbo Bu |
| {{EUVD-2026-95996}} | 9.1 | Muhammad Usama Sardar, Viacheslav Dubeyko, Jean-Marie Jacquet, and Songbo Bu |
| {{CVE-2026-108266}} | 9.1 | Muhammad Usama Sardar, Viacheslav Dubeyko, Jean-Marie Jacquet, and Songbo Bu |
| {{EUVD-2026-95997}} | 9.1 | Muhammad Usama Sardar, Viacheslav Dubeyko, Jean-Marie Jacquet, and Songbo Bu |
| {{CVE-2026-108267}} | 9.1 | Muhammad Usama Sardar, Viacheslav Dubeyko, Jean-Marie Jacquet, and Songbo Bu |
| {{EUVD-2026-96017}} | 9.1 | Muhammad Usama Sardar, Viacheslav Dubeyko, Jean-Marie Jacquet, and Songbo Bu |
| {{CVE-2026-108268}} | 9.1 | Muhammad Usama Sardar, Viacheslav Dubeyko, Jean-Marie Jacquet, and Songbo Bu |
| {{EUVD-2026-96018}} | 9.1 | Muhammad Usama Sardar, Viacheslav Dubeyko, Jean-Marie Jacquet, and Songbo Bu |
| {{CVE-2026-108269}} | 9.1 | Muhammad Usama Sardar, Viacheslav Dubeyko, Jean-Marie Jacquet, and Songbo Bu |
| {{EUVD-2026-96019}} | 9.1 | Muhammad Usama Sardar, Viacheslav Dubeyko, Jean-Marie Jacquet, and Songbo Bu |
| {{CVE-2026-108361}} | 7.2 | Muhammad Usama Sardar |
| {{EUVD-2026-97782}} | 7.2 | Muhammad Usama Sardar |
| {{CVE-2026-108362}} | 9.1 | Muhammad Usama Sardar |
| {{EUVD-2026-97781}} | 9.1 | Muhammad Usama Sardar |
| {{CVE-2026-109358}} | 8.5 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar |
| {{EUVD-2026-97660}} | 8.5 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar |
| {{CVE-2026-109359}} | 8.7 | Sebastian Jylanki |
| {{EUVD-2026-97661}} | 8.7 | Sebastian Jylanki |
| {{CVE-2026-112377}} | 9.1 | Muhammad Usama Sardar |
| [GHSA-86rg-3pxr-6h8c](https://github.com/veraison/services/security/advisories/GHSA-86rg-3pxr-6h8c) |  3.7 | Songbo Bu and Chengxin Huang; independently by Kaled Aljebur  |
| [GHSA-x3w3-7mvg-hxw5](https://github.com/agentrust-io/weight-custody-manifest/security/advisories/GHSA-x3w3-7mvg-hxw5) | 5.9 | Muhammad Usama Sardar |
| [GHSA-jr5r-w684-fg5m](https://github.com/agentrust-io/weight-custody-manifest/security/advisories/GHSA-jr5r-w684-fg5m) | 5.9 | Muhammad Usama Sardar |
| [GHSA-2w6f-8xrm-f9xw](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-2w6f-8xrm-f9xw) |  8.3 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-4456-rr46-r7v6](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-4456-rr46-r7v6) |  8.2 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-4pqf-h3v4-fq3c](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-4pqf-h3v4-fq3c) |  2.3 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-58mm-x75f-qv9h](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-58mm-x75f-qv9h) |  6.9 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-83wg-c3jj-cf77](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-83wg-c3jj-cf77) |  9.2 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-gh56-wjpj-xppq](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-gh56-wjpj-xppq) |  8.2 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-j83r-456j-5qj2](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-j83r-456j-5qj2) |  6.9 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-qp28-6j56-j83v](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-qp28-6j56-j83v) |  9.2 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [GHSA-qrvp-grrm-qpqv](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-qrvp-grrm-qpqv) |  9.4 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{CVE-2026-119344}} | 9.1 | Muhammad Usama Sardar |
| {{EUVD-2026-117558}} | 9.1 | Muhammad Usama Sardar |
| {{CVE-2026-119345}} | 7.2 | Muhammad Usama Sardar |
| {{EUVD-2026-117556}} | 7.2 | Muhammad Usama Sardar |
| {{CVE-2026-129092}} | 7.0 | Muhammad Usama Sardar |
| {{EUVD-2026-125432}} | 7.0 | Muhammad Usama Sardar |
| [CVE-2026-137018](https://www.cve.org/CVERecord?id=CVE-2026-137018) | 9.8 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar |
| {{EUVD-2026-139559}} | 9.8 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar |
| [CVE-2026-137019](https://www.cve.org/CVERecord?id=CVE-2026-137019) | 9.1 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{EUVD-2026-139561}} | 9.1 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar |
| [CVE-2026-137020](https://www.cve.org/CVERecord?id=CVE-2026-137020) | 6.5 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{EUVD-2026-139562}} | 6.5 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [CVE-2026-137021](https://www.cve.org/CVERecord?id=CVE-2026-137021) | 8.2 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{EUVD-2026-139563}} | 8.2 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar |
| [CVE-2026-137022](https://www.cve.org/CVERecord?id=CVE-2026-137022) | 7.4 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{EUVD-2026-139564}} | 7.4 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar |
| [CVE-2026-137023](https://www.cve.org/CVERecord?id=CVE-2026-137023) | 6.3 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{EUVD-2026-139566}} | 6.3 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar |
| [CVE-2026-137024](https://www.cve.org/CVERecord?id=CVE-2026-137024) | 7.5 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{EUVD-2026-139567}} | 7.5 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar |
| [CVE-2026-137025](https://www.cve.org/CVERecord?id=CVE-2026-137025) | 7.5 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{EUVD-2026-139611}} | 7.5 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar |
| [CVE-2026-137026](https://www.cve.org/CVERecord?id=CVE-2026-137026) | 7.7 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{EUVD-2026-139612}} | 7.7 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [CVE-2026-137027](https://www.cve.org/CVERecord?id=CVE-2026-137027) | 5.3 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{EUVD-2026-139614}} | 5.3 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| [CVE-2026-137028](https://www.cve.org/CVERecord?id=CVE-2026-137028) | 4.4 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{EUVD-2026-139616}} | 4.4 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar |
| [CVE-2026-137029](https://www.cve.org/CVERecord?id=CVE-2026-137029) | 3.7 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{EUVD-2026-139617}} | 3.7 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar |
| [CVE-2026-137030](https://www.cve.org/CVERecord?id=CVE-2026-137030) | 4.2 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{EUVD-2026-139620}} | 4.2 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar |
| {{GHSA-fg4x-3qwj-v2w5}} | 6.9 | Muhammad Usama Sardar  |
| {{AVD-2026-145829}} | 9.1 | Muhammad Usama Sardar and Songbo Bu |
| {{GHSA-cfr4-mrfp-44px}} | 9.1 | Muhammad Usama Sardar and Songbo Bu |
| {{CVE-2026-151949}} | 7.5 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar; independently by XOR  |
| {{EUVD-2026-167289}} | 7.5 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar; independently by XOR  |
| {{CVE-2026-152000}} | 7.5 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar; independently by XOR  |
| {{EUVD-2026-167336}} | 7.5 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar; independently by XOR  |
| {{CVE-2026-152001}} | 7.5 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar  |
| {{EUVD-2026-168896}} | 7.5 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar  |
| {{CVE-2026-152002}} | 5.5 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar  |
| {{EUVD-2026-167388}} | 5.5 | Chengxin Huang, Songbo Bu, and Muhammad Usama Sardar  |
| {{CVE-2026-152003}} | 4.3 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{EUVD-2026-167390}} | 4.3 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{CVE-2026-152004}} | 6.5 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
| {{EUVD-2026-167392}} | 6.5 | Songbo Bu, Chengxin Huang, and Muhammad Usama Sardar  |
{: title="GHSAs/CVEs for implementations of early attestation and finders in (roughly) chronological order of publishing.  CVSS scores marked with * are preliminary"}

# Intra-handshake.fail

## Overview

{{Intra-handshake.fail}} and {{EarlyAttestationTschuess}} present the formal specification and analysis of the candidate binding mechanisms for binding in early (intra-handshake) attestation for standardization for attested TLS protocols:

| No. | Binding mechanism | Used in | Artifacts |
| 1. | Client’s TLS nonce | - | [binder1](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder1) |
| 2. | Client’s attestation nonce | - | [binder2](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder2) |
| 3. | Early exporter | - | [binder3](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder3) |
| 4. | Server’s public key | - | [binder4](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder4) |
| 5. | Combination of #2 and #3 | - | [binder5](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder5) |
| 6. | Combination of #2 and #4 | [Edgeless Systems Contrast](https://github.com/CCC-Attestation/meetings/blob/main/materials/MarkusRudy.contrast-atls-ccc-attestation.pdf); [Cocos AI v0.8.2](https://www.sns-itrust6g.com/wp-content/uploads/2025/12/Webinar-Architecting-Trust-CONFIDENTIAL6G.pdf);  [CCC Attestation SIG](https://github.com/CCC-Attestation)'s adopted project [intra-handshake attestation](https://github.com/ccc-attestation/attested-tls-poc); [Meta's AI updated spec](https://ai.meta.com/static-resource/private-processing-technical-whitepaper) | [binder6](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder6) |
| 7. | Combination of #2, #3, and #4 | {{I-D.fossati-tls-attestation-06}} | [binder7](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder7) |
{: title="Binding mechanisms, implementations and ProVerif artifacts"}

~~~
In {{Intra-handshake.fail}} and {{EarlyAttestationTschuess}},
we provide a formal proof of insecurity of all the above candidate
binding mechanisms of intra-handshake attestation using the
state-of-the-art tool ProVerif and propose a mitigation for the
discovered security vulnerabilities. Our study reveals that it may
not be possible to achieve strong application-traffic (level 3)
binding using intra-handshake attestation alone without additional
assumptions. This can be exploited for relay attacks, where an attacker
makes a client accept an evidence from a different machine.
So the client cannot be sure that it connects to its desired server.
~~~


We responsibly disclosed the vulnerabilities in early attestation to the vendors, which resulted in:

- {{CVE-2026-33697}} of CVSS 7.5 against Cocos AI
- {{CVE-2026-100835}} of CVSS 9.1 against Edgeless Systems Contrast < v1.16.0
- {{CVE-2026-112377}} of CVSS 9.1 against CCC Attestation SIG
- {{CVE-2026-108362}} of CVSS 9.1 against Privasys
- {{CVE-2026-108265}} of CVSS 9.1 against Privasys
- {{CVE-2026-108266}} of CVSS 9.1 against Privasys
- {{CVE-2026-108267}} of CVSS 9.1 against Privasys
- {{CVE-2026-108268}} of CVSS 9.1 against Privasys
- {{CVE-2026-108269}} of CVSS 9.1 against Privasys
- {{CVE-2026-119344}} of CVSS 9.1 against Cocos AI

## Modeling Other Binding Mechanisms

The artifacts are quite flexible for modification and testing of different intra-handshake attestation binding mechanisms by simply changing single `rdata` parameter in the Client and Server processes. Folder [aggregate](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/aggregate) contains all analyzed and proposed binding mechanisms in {{Intra-handshake.fail}} to select via comment and uncomment. Other folders contain one specific binding mechanism.

## SEAT-Early-Attestation

The draft {{I-D.fossati-seat-early-attestation}} is an extension of the provably vulnerable (and withdrawn) draft {{I-D.fossati-tls-attestation-10}} with the following two main changes from a formal perspective:

1. Binder has been updated
2. Optional post-handshake attestation part has been added for re-attestation

The current binder in {{I-D.fossati-seat-early-attestation}} does not prevent relay attacks as there is no **shared secret** in the binder. In addition to the formal analysis in {{Intra-handshake.fail}}, see {{TLS-RA}} for arguments why shared secret is necessary to prevent relay attacks. {{EarlyAttestationTschuess}} presents a thorough formal analysis of early attestation part of {{I-D.fossati-seat-early-attestation}} describing the properties it breaks.

Post-handshake attestation part of {{I-D.fossati-seat-early-attestation}} may prevent relay attacks, but then the **additional complexity** of intra-handshake attestation is unjustified.

# Threat Model
Each paper has a dedicated section on threat model under which the analysis is done. For example, the threat model is explained in Sec. 6.1 of {{Intra-handshake.fail}} and Sec. 4 of {{ID-Crisis}}. This section provides additional details.

Beyond post-generation leakage of `privEK` considered in {{Intra-handshake.fail}}, the same adversary capability may arise from failures during key generation or entropy provisioning. Platform-attestation keys and workload-controlled TLS keys belong to distinct key-generation domains: for example, in AMD SEV-SNP the VCEK is derived by SNP firmware from chip-unique secrets and a TCB version, while several other platform secrets are specified as CSRNG-generated; by contrast, `privEK` and TLS (EC)DHE private values are typically generated by software executing inside the confidential VM using the guest OS or cryptographic-library random subsystem. Furthermore, SEV-SNP `REPORT_DATA` is supplied by the guest and incorporated into the signed attestation report without being interpreted by SNP firmware; consequently, valid Evidence can authenticate a binding value without attesting the entropy provenance, generation procedure, or exclusive possession of the corresponding private key. The `LEK(privEK)` capability should therefore also encompass predictable or repeated key generation caused by deficient entropy, cloned or rolled-back DRBG state, defective software or firmware, or malicious provisioning. [CVE-2025-62626](https://www.amd.com/en/resources/product-security/bulletin/amd-sb-7055.html) provides a concrete manufacturer-layer fault model: affected AMD Zen 5 processors could return insufficiently random values from certain `RDSEED` forms while incorrectly signaling success. This does not establish compromise of the AMD-SP-internal CSRNG or of a specific attested-TLS implementation, but demonstrates that ideal-randomness assumptions can fail below the protocol layer; software dependencies such as OpenSSL's `--with-rand-seed=rdcpu` ([OpenSSL 3.5.0 INSTALL.md](https://github.com/openssl/openssl/blob/openssl-3.5.0/INSTALL.md)), which can use `RDSEED` or `RDRAND` as CSPRNG seed input, illustrate a possible propagation path from hardware entropy interfaces to workload TLS key generation.

## Low-Level Mapping of the System Model

Figure 2 of {{Intra-handshake.fail}} provides a TEE-agnostic protocol-level
abstraction. For a low-level view, the following table maps the abstract
components to representative Intel TDX and AMD SEV-SNP implementations.

| Fig. 2 element       | Intel TDX                                        | AMD SEV-SNP                                      |
| -------------------- | ------------------------------------------------ | ------------------------------------------------ |
| **Physical Machine** | TDX-capable Intel platform                       | SEV-SNP-capable AMD platform                     |
| **CC Platform**      | CPU HW + TDX Module + attestation infrastructure | CPU HW + AMD-SP/SNP (system) firmware + RMP/SEV machinery |
| **Quoting Agent**    | TD QE                      | AMD-SP / SNP attestation (VM) firmware                |
| **Confidential VM**               | Trust Domain (TD)                                | Part of SNP confidential VM                              |
| **Network stack**    | Part of guest OS + TLS library inside TD                 | Part of guest OS + TLS library inside SNP guest          |
| **HSM/TPM**          | Secure element                          |  Secure element                          |
| **`privAK`**         | Attestation key of TD Quoting Enclave             | VCEK/VLEK signing key                            |
| **`privEK`**         | Workload/TLS-side ephemeral key                  | Workload/TLS-side ephemeral key                  |
| **`privLTK`**        | Long-term key in secure element                  | Long-term key in secure element                  |
{: title="Mapping of the abstract system model to representative CC implementations"}

The key material shown in the abstract model belongs to different implementation
and trust domains. The following table provides a corresponding low-level view.

| Component/key         | Runs/lives where?                    | Type                                    | Randomness/key source |
| --------------------- | ------------------------------------ | --------------------------------------- | --------------------- |
| TLS ECDHE             | Inside network stack               | Network stack                          | OS/library CSPRNG     |
| `privEK`              | Inside confidential VM               | Guest software                          | OS/library CSPRNG     |
| AK      | Quoting Agent        | Firmware/enclave/platform key hierarchy | Platform-specific     |
| Memory-encryption key | CC Platform      | Hardware/firmware managed               | Platform RNG/KDF      |
| `REPORT_DATA`         | Created by Guest Software | Data binding                            | No independent entropy requirement |
{: title="Low-level implementation and key-generation domains"}

Per-VM memory-encryption key is used to encrypt confidential VM's RAM.


# Detailed Vulnerability Disclosure Timeline and Public Acknowledgements by Affected Vendors

| Event | Date |
|---|---|
| Our initial responsible disclosure to vendor | 07 Oct, 2025 |
| Acknowledgement by vendor | 14 Dec, 2025 |
| Information to the [IETF](https://mailarchive.ietf.org/arch/msg/rats/6gbqx0XY8WYrH3Mx4vO8n2-uKgY/) | 11 Jan, 2026 |
| [Public announcement](https://web.archive.org/web/20260227160554/https://www.ultraviolet.rs/blog/tee-tls-privacy/) by vendor | 27 Feb, 2026 |
| Cocos AI published {{GHSA-Cocos-AI}}  [**Severity = HIGH (CVSS 7.8)**] | 23 March, 2026 |
| CVE {{CVE-2026-33697}} published  [**Severity = HIGH (CVSS 7.5)**] | 26 March, 2026 |
| ENISA published EUVD {{EUVD-2026-16488}}  [**Severity = HIGH (CVSS 7.5)**] | 26 March, 2026 |
| [Acknowledgment](https://github.com/Privasys/rustls/releases/tag/privasys-v0.8.1) by Privasys for rustls {{CVE-2026-33697}} [**Severity = HIGH (CVSS 7.5)**] | 9 July, 2026 |
| [Acknowledgment](https://github.com/Privasys/go/releases/tag/privasys-v0.5.1-go1.26.5) by Privasys for go {{CVE-2026-33697}} [**Severity = HIGH (CVSS 7.5)**] | 10 July, 2026 |
| [CCC implementation](https://github.com/ccc-attestation/attested-tls-poc) declared [vulnerable to relay attacks](https://github.com/CCC-Attestation/attested-tls-poc/pull/58) | 17 July, 2026 |
| Vulnerable [CCC implementation repo](https://github.com/ccc-attestation/attested-tls-poc) archived | 22 July, 2026 |
| Vulnerable draft {{I-D.fossati-tls-attestation-10}} withdrawn by authors |  23 July, 2026 |
| Edgeless Systems published {{GHSA-Edgeless-Systems}} [**Severity = HIGH (CVSS 7.4)**] | 29 July, 2026 |
| Cocos AI published {{GHSA-Cocos-AI2}}  [**Severity = CRITICAL (CVSS 9.1)**] | 16 August, 2026 |
| Cocos AI published {{GHSA-Cocos-AI3}}  [**Severity = CRITICAL (CVSS 9.1)**] | 16 August, 2026 |
| Edgeless Systems published {{GHSA-Edgeless-Systems2}} [**Severity = CRITICAL (CVSS 9.0-10.0)**] | 24 August, 2026 |
| {{I-D.ritz-seat-facts}} archived | 2 September, 2026 |
| Privasys published {{GHSA-Privasys-rustls}} [**Severity = CRITICAL (CVSS 9.1)**] | 3 September, 2026 |
| Privasys published {{GHSA-Privasys-go}} [**Severity = CRITICAL (CVSS 9.1)**] | 3 September, 2026 |
| Privasys published {{GHSA-Privasys-eov}} [**Severity = CRITICAL (CVSS 9.1)**] | 3 September, 2026 |
| Privasys published {{GHSA-Privasys-eom}} [**Severity = CRITICAL (CVSS 9.1)**] | 3 September, 2026 |
| Privasys published {{GHSA-Privasys-rtc}} [**Severity = CRITICAL (CVSS 9.1)**] | 3 September, 2026 |
| Privasys archived early attestation in rustls and moved to post-handshake attestation | 4 September, 2026 |
| Privasys archived early attestation in go and moved to post-handshake attestation | 4 September, 2026 |
| Privasys published {{GHSA-Privasys-rtc-da}} [**Severity = HIGH (CVSS 7.4)**] | 6 September, 2026 |
| Privasys published {{GHSA-Privasys-rtc-tcu}} [**Severity = MEDIUM (CVSS 6.3)**] | 6 September, 2026 |
| CVE {{CVE-2026-92701}} published [**Severity = CRITICAL (CVSS 9.1)**] | 18 September, 2026 |
| CVE {{CVE-2026-92702}} published [**Severity = CRITICAL (CVSS 9.1)**] | 18 September, 2026 |
| ENISA published EUVD {{EUVD-2026-83194}} [**Severity = CRITICAL (CVSS 9.1)**] | 18 September, 2026 |
| ENISA published EUVD {{EUVD-2026-83192}} [**Severity = CRITICAL (CVSS 9.1)**] | 18 September, 2026 |
| Privasys published [GHSA-322v-xwfj-63cm](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-322v-xwfj-63cm) | 19 September, 2026  |
| Privasys published [GHSA-m9p9-3hxp-4j6j](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-m9p9-3hxp-4j6j) | 19 September, 2026 |
| Privasys published [GHSA-ppc4-fg56-x397](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-ppc4-fg56-x397) | 19 September, 2026 |
| Privasys published [GHSA-6j47-3cm6-9cg6](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-6j47-3cm6-9cg6) | 19 September, 2026 |
| Privasys published [GHSA-4755-rh6c-694j](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-4755-rh6c-694j) | 19 September, 2026 |
| Privasys published [GHSA-6f8q-88mv-c8vr](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-6f8q-88mv-c8vr) | 19 September, 2026 |
| Privasys published [GHSA-qqq3-6c47-684v](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-qqq3-6c47-684v) | 19 September, 2026 |
| Privasys published [GHSA-xxr6-w252-4ggx](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-xxr6-w252-4ggx) | 19 September, 2026 |
| Privasys published [GHSA-fmrx-fjqw-37gp](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-fmrx-fjqw-37gp) | 19 September, 2026 |
| Privasys published [GHSA-f96w-jjf8-xpw3](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-f96w-jjf8-xpw3) | 19 September, 2026 |
| Privasys published [GHSA-fqrx-3wc2-4g49](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-fqrx-3wc2-4g49) | 19 September, 2026 |
| Privasys published [GHSA-mrgr-34cc-fcg8](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-mrgr-34cc-fcg8) | 19 September, 2026 |
| Privasys published [GHSA-wqf9-jfmm-f68v](https://github.com/Privasys/enclave-os-mini/security/advisories/GHSA-wqf9-jfmm-f68v) | 19 September, 2026 |
| Edgeless Systems published {{GHSA-Edgeless-Systems3}} | 24 September, 2026 |
| Edgeless Systems published {{GHSA-Edgeless-Systems4}} | 24 September, 2026 |
| Cocos AI published {{GHSA-Cocos-AI4}}  [**Severity = HIGH (CVSS 7.4)**] | 25 September, 2026 |
| Cocos AI published {{GHSA-Cocos-AI5}}  [**Severity = MODERATE (CVSS 6.3)**] | 25 September, 2026 |
| GitHub published {{GHSA-Edgeless-Systems5}} | 27 September, 2026 |
| CVE {{CVE-2026-100835}} published  [**Severity = CRITICAL (CVSS 9.1)**] | 27 September, 2026 |
| ENISA published EUVD {{EUVD-2026-87851}}  [**Severity = CRITICAL (CVSS 9.1)**] | 27 September, 2026 |
| CVE {{CVE-2026-100833}} published  [**Severity = CRITICAL (CVSS 9.6)**] | 27 September, 2026 |
| ENISA published EUVD {{EUVD-2026-87853}}  [**Severity = HIGH (CVSS 8.6)**] | 27 September, 2026 |
| Veraison published [GHSA-q46g-34w4-vhmp](https://github.com/veraison/services/security/advisories/GHSA-q46g-34w4-vhmp) | 1 October, 2026 |
| Veraison published [GHSA-jj9v-7353-35cv](https://github.com/veraison/services/security/advisories/GHSA-jj9v-7353-35cv) | 1 October, 2026 |
| Veraison published [GHSA-9rfg-55gm-hwvw](https://github.com/veraison/services/security/advisories/GHSA-9rfg-55gm-hwvw) | 1 October, 2026 |
| Veraison published [GHSA-ccfw-q8vr-cww3](https://github.com/veraison/services/security/advisories/GHSA-ccfw-q8vr-cww3) | 1 October, 2026 |
| Veraison published [GHSA-ffg7-hfjp-rj7v](https://github.com/veraison/services/security/advisories/GHSA-ffg7-hfjp-rj7v) | 1 October, 2026 |
| Veraison published [GHSA-cxxj-pvvx-6xcv](https://github.com/veraison/services/security/advisories/GHSA-cxxj-pvvx-6xcv) | 1 October, 2026 |
| Veraison published [GHSA-pv6g-4385-q8c8](https://github.com/veraison/services/security/advisories/GHSA-pv6g-4385-q8c8) | 1 October, 2026 |
| Edgeless Systems published {{GHSA-Edgeless-Systems7}} [**Severity = LOW (CVSS 2.6)**] | 8 October, 2026 |
| CVE {{CVE-2026-108265}} published  [**Severity = CRITICAL (CVSS 9.1)**] | 9 October, 2026 |
| ENISA published EUVD {{EUVD-2026-95996}}  [**Severity = CRITICAL (CVSS 9.1)**] | 9 October, 2026 |
| CVE {{CVE-2026-108266}} published  [**Severity = CRITICAL (CVSS 9.1)**] | 9 October, 2026 |
| ENISA published EUVD {{EUVD-2026-95997}}  [**Severity = CRITICAL (CVSS 9.1)**] | 9 October, 2026 |
| CVE {{CVE-2026-108267}} published  [**Severity = CRITICAL (CVSS 9.1)**] | 9 October, 2026 |
| ENISA published EUVD {{EUVD-2026-96017}}  [**Severity = CRITICAL (CVSS 9.1)**] | 9 October, 2026 |
| CVE {{CVE-2026-108268}} published  [**Severity = CRITICAL (CVSS 9.1)**] | 9 October, 2026 |
| ENISA published EUVD {{EUVD-2026-96018}}  [**Severity = CRITICAL (CVSS 9.1)**] | 9 October, 2026 |
| CVE {{CVE-2026-108269}} published  [**Severity = CRITICAL (CVSS 9.1)**] | 9 October, 2026 |
| ENISA published EUVD {{EUVD-2026-96019}}  [**Severity = CRITICAL (CVSS 9.1)**] | 9 October, 2026 |
| CVE {{CVE-2026-108361}} published  [**Severity = HIGH (CVSS 7.2)**] | 12 October, 2026 |
| ENISA published EUVD {{EUVD-2026-97782}}  [**Severity = HIGH (CVSS 7.2)**] | 12 October, 2026 |
| CVE {{CVE-2026-108362}} published  [**Severity = CRITICAL (CVSS 9.1)**] | 12 October, 2026 |
| ENISA published EUVD {{EUVD-2026-97781}}  [**Severity = CRITICAL (CVSS 9.1)**] | 12 October, 2026 |
| CVE {{CVE-2026-109358}} published  [**Severity = HIGH (CVSS 8.5)**] | 12 October, 2026 |
| ENISA published {{EUVD-2026-97660}} | 12 October, 2026 |
| CVE {{CVE-2026-109359}} published  [**Severity = HIGH (CVSS 8.7)**] | 12 October, 2026 |
| ENISA published {{EUVD-2026-97661}} | 12 October, 2026 |
| kernel.org published {{CVE-2026-98432}} [**Severity = CRITICAL (CVSS 9.8)**] | 15 October, 2026 |
| Veraison published [GHSA-86rg-3pxr-6h8c](https://github.com/veraison/services/security/advisories/GHSA-86rg-3pxr-6h8c) [**Severity = LOW (CVSS 3.7)**] | 16 October, 2026 |
| CVE {{CVE-2026-112377}} published  [**Severity = CRITICAL (CVSS 9.1)**] | 19 October, 2026 |
| ENISA published EUVD {{EUVD-2026-104535}}  [**Severity = CRITICAL (CVSS 9.1)**] | 19 October, 2026 |
| WCM published [GHSA-x3w3-7mvg-hxw5](https://github.com/agentrust-io/weight-custody-manifest/security/advisories/GHSA-x3w3-7mvg-hxw5) [**Severity = MEDIUM (CVSS 5.9)**] | 19 October, 2026 |
| WCM published [GHSA-jr5r-w684-fg5m](https://github.com/agentrust-io/weight-custody-manifest/security/advisories/GHSA-jr5r-w684-fg5m) [**Severity = MEDIUM (CVSS 5.9)**] | 19 October, 2026 |
| Privasys published [GHSA-2w6f-8xrm-f9xw](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-2w6f-8xrm-f9xw) [**Severity = HIGH (CVSS 8.3)**] | 20 October, 2026 |
| Privasys published [GHSA-4456-rr46-r7v6](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-4456-rr46-r7v6) [**Severity = HIGH (CVSS 8.2)**] | 20 October, 2026 |
| Privasys published [GHSA-4pqf-h3v4-fq3c](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-4pqf-h3v4-fq3c) [**Severity = LOW (CVSS 2.3)**] | 20 October, 2026 |
| Privasys published [GHSA-58mm-x75f-qv9h](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-58mm-x75f-qv9h) [**Severity = MODERATE (CVSS 6.9)**] | 20 October, 2026 |
| Privasys published [GHSA-83wg-c3jj-cf77](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-83wg-c3jj-cf77) [**Severity = CRITICAL (CVSS 9.2)**] | 20 October, 2026 |
| Privasys published [GHSA-gh56-wjpj-xppq](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-gh56-wjpj-xppq) [**Severity = HIGH (CVSS 8.2)**] | 20 October, 2026 |
| Privasys published [GHSA-j83r-456j-5qj2](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-j83r-456j-5qj2) [**Severity = MODERATE (CVSS 6.9)**] | 20 October, 2026 |
| Privasys published [GHSA-qp28-6j56-j83v](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-qp28-6j56-j83v) [**Severity = CRITICAL (CVSS 9.2)**] | 20 October, 2026 |
| Privasys published [GHSA-qrvp-grrm-qpqv](https://github.com/Privasys/enclave-os-virtual/security/advisories/GHSA-qrvp-grrm-qpqv) [**Severity = CRITICAL (CVSS 9.4)**] | 20 October, 2026 |
| VulnCheck published {{CVE-2026-116197}} [**Severity = LOW (CVSS 2.6)**] | 25 October, 2026 |
| {{CVE-2026-119344}} published [**Severity = CRITICAL (CVSS 9.1)**] | 2 November, 2026 |
| ENISA published {{EUVD-2026-117558}} | 5 November, 2026 |
| {{CVE-2026-119345}} published [**Severity = HIGH (CVSS 7.2)**] | 2 November, 2026 |
| ENISA published {{EUVD-2026-117556}} | 5 November, 2026 |
| Edgeless Systems published {{GHSA-Edgeless-Systems8}} [**Severity = HIGH (CVSS 8.1)**] | 6 November, 2026 |
| {{CVE-2026-129092}} published [**Severity = HIGH (CVSS 7.0)**] | 13 November, 2026 |
| ENISA published {{EUVD-2026-125432}} | 13 November, 2026 |
| Edgeless Systems published {{GHSA-Edgeless-Systems9}} / {{CVE-2026-145606}} [**Severity = HIGH (CVSS 7.9)**] | 20 November, 2026 |
| GitHub published [CVE-2026-137018](https://www.cve.org/CVERecord?id=CVE-2026-137018) | 30 November, 2026 |
| ENISA published {{EUVD-2026-139559}} | 30 November, 2026 |
| GitHub published [CVE-2026-137019](https://www.cve.org/CVERecord?id=CVE-2026-137019) | 30 November, 2026 |
| ENISA published {{EUVD-2026-139561}} | 30 November, 2026 |
| GitHub published [CVE-2026-137020](https://www.cve.org/CVERecord?id=CVE-2026-137020) | 30 November, 2026 |
| ENISA published {{EUVD-2026-139562}} | 30 November, 2026 |
| GitHub published [CVE-2026-137021](https://www.cve.org/CVERecord?id=CVE-2026-137021) | 30 November, 2026 |
| ENISA published {{EUVD-2026-139563}} | 30 November, 2026 |
| GitHub published [CVE-2026-137022](https://www.cve.org/CVERecord?id=CVE-2026-137022) | 30 November, 2026 |
| ENISA published {{EUVD-2026-139564}} | 30 November, 2026 |
| GitHub published [CVE-2026-137023](https://www.cve.org/CVERecord?id=CVE-2026-137023) | 30 November, 2026 |
| ENISA published {{EUVD-2026-139566}} | 30 November, 2026 |
| GitHub published [CVE-2026-137024](https://www.cve.org/CVERecord?id=CVE-2026-137024) | 30 November, 2026 |
| ENISA published {{EUVD-2026-139567}} | 30 November, 2026 |
| GitHub published [CVE-2026-137025](https://www.cve.org/CVERecord?id=CVE-2026-137025) | 30 November, 2026 |
| ENISA published {{EUVD-2026-139611}} | 30 November, 2026 |
| GitHub published [CVE-2026-137026](https://www.cve.org/CVERecord?id=CVE-2026-137026) | 30 November, 2026 |
| ENISA published {{EUVD-2026-139612}} | 30 November, 2026 |
| GitHub published [CVE-2026-137027](https://www.cve.org/CVERecord?id=CVE-2026-137027) | 30 November, 2026 |
| ENISA published {{EUVD-2026-139614}} | 30 November, 2026 |
| GitHub published [CVE-2026-137028](https://www.cve.org/CVERecord?id=CVE-2026-137028) | 30 November, 2026 |
| ENISA published {{EUVD-2026-139616}} | 30 November, 2026 |
| GitHub published [CVE-2026-137029](https://www.cve.org/CVERecord?id=CVE-2026-137029) | 30 November, 2026 |
| ENISA published {{EUVD-2026-139617}} | 30 November, 2026 |
| GitHub published [CVE-2026-137030](https://www.cve.org/CVERecord?id=CVE-2026-137030) | 30 November, 2026 |
| ENISA published {{EUVD-2026-139620}} | 30 November, 2026 |
| Cocos AI published {{GHSA-fg4x-3qwj-v2w5}} | 30 November, 2026 |
| GitHub published {{GHSA-cfr4-mrfp-44px}} | 6 December, 2026 |
| {{AVD-2026-145829}} published | 6 December, 2026 |
| VulnCheck published {{CVE-2026-145606}} [**Severity = CRITICAL (CVSS 9.2)**] | 6 December, 2026 |
| GitHub published {{CVE-2026-151949}} | 26 December, 2026 |
| ENISA published {{EUVD-2026-167289}} | 26 December, 2026 |
| GitHub published {{CVE-2026-152000}} | 26 December, 2026 |
| ENISA published {{EUVD-2026-167336}} | 26 December, 2026 |
| GitHub published {{CVE-2026-152002}} | 26 December, 2026 |
| ENISA published {{EUVD-2026-167388}} | 26 December, 2026 |
| GitHub published {{CVE-2026-152003}} | 26 December, 2026 |
| ENISA published {{EUVD-2026-167390}} | 26 December, 2026 |
| GitHub published {{CVE-2026-152004}} | 26 December, 2026 |
| ENISA published {{EUVD-2026-167392}} | 26 December, 2026 |
| GitHub published {{CVE-2026-152001}} | 28 December, 2026 |
| ENISA published {{EUVD-2026-168896}} | 28 December, 2026 |
{: title="Detailed vulnerability disclosure timeline and acknowledgements"}

**Neither the GHSAs nor the CVEs have any dependency whatsoever on the considered threat model with `WeakHash`, `WeakDH`, or `BadElement`.** They hold independent of those, i.e., with `StrongHash` and `StrongDH` and all good elements within a group.

# EU ENISA

European Union's [ENISA](https://euvd.enisa.europa.eu/homepage) has independently published the following EUVDs to acknowledge the vulnerabilities.

| EUVD | CVSS | [Severity](https://nvd.nist.gov/vuln-metrics/cvss) |
|---|---|---|
| {{EUVD-2026-16488}} | 7.5 | High |
| {{EUVD-2026-83194}} | 9.1 | Critical |
| {{EUVD-2026-83192}} | 9.1 | Critical |
| {{EUVD-2026-87851}} | 9.1 | Critical |
| {{EUVD-2026-87853}} | 8.6 | High |
| {{EUVD-2026-95996}} | 9.1 | Critical |
| {{EUVD-2026-95997}} | 9.1 | Critical |
| {{EUVD-2026-96017}} | 9.1 | Critical |
| {{EUVD-2026-96018}} | 9.1 | Critical |
| {{EUVD-2026-96019}} | 9.1 | Critical |
| {{EUVD-2026-97660}} | 8.5 | High |
| {{EUVD-2026-97661}} | 8.7 | High |
| {{EUVD-2026-97782}} | 7.2 | High |
| {{EUVD-2026-97781}} | 9.1 | Critical |
| {{EUVD-2026-104535}} | 9.1 | Critical |
| {{EUVD-2026-117556}} | 7.2 | High |
| {{EUVD-2026-117558}} | 9.1 | Critical |
| {{EUVD-2026-125432}} | 7.0 | High |
| {{EUVD-2026-139559}} | 9.8 | Critical |
| {{EUVD-2026-139561}} | 9.1 | Critical |
| {{EUVD-2026-139562}} | 6.5 | Medium |
| {{EUVD-2026-139563}} | 8.2 | High |
| {{EUVD-2026-139564}} | 7.4 | High |
| {{EUVD-2026-139566}} | 6.3 | Medium |
| {{EUVD-2026-139567}} | 7.5 | High |
| {{EUVD-2026-139611}} | 7.5 | High |
| {{EUVD-2026-139612}} | 7.7 | High |
| {{EUVD-2026-139614}} | 5.3 | Medium |
| {{EUVD-2026-139616}} | 4.4 | Medium |
| {{EUVD-2026-139617}} | 3.7 | Low |
| {{EUVD-2026-139620}} | 4.2 | Medium |
| {{EUVD-2026-167289}} | 7.5 | High |
| {{EUVD-2026-167336}} | 7.5 | High |
| {{EUVD-2026-167388}} | 5.5 | Medium |
| {{EUVD-2026-167390}} | 4.3 | Medium |
| {{EUVD-2026-167392}} | 6.5 | Medium |
| {{EUVD-2026-168896}} | 7.5 | High |
{: title="ENISA's issued EUVDs"}

# Comparison with Other Vulnerabilities in Confidential Computing Literature
{: #sec-cvss-scores }

Severity is based on [NIST metrics](https://nvd.nist.gov/vuln-metrics/cvss).

| Vulnerability | CVE | CVSS | [Severity](https://nvd.nist.gov/vuln-metrics/cvss) |
|---|---|---|---|
| [wiretap.fail](https://wiretap.fail/files/wiretap.pdf) | No CVE ([Intel](https://www.intel.com/content/www/us/en/security-center/announcement/intel-security-announcement-2025-10-28-001.html) and [AMD](https://www.amd.com/en/resources/product-security/bulletin/amd-sb-3040.html) announcements) | - | None |
| [TEE.fail](https://tee.fail/files/paper.pdf) | No CVE | - | None |
| [DDRop](https://ddropattack.eu/ddrop.pdf) | No CVE ([Intel](https://www.intel.com/content/www/us/en/security-center/announcement/intel-security-announcement-2026-08-11-001.html) and [AMD](https://www.amd.com/en/resources/product-security/bulletin/amd-sb-3048.html) announcements) | - | None |
| [TDXdown](https://dl.acm.org/doi/10.1145/3658644.3690230) | [Intel](https://www.intel.com/content/www/us/en/security-center/announcement/intel-security-announcement-2024-10-08-001.html) | 2.5 | Low |
| [Staleus](https://xca-attacks.github.io/staleus/staleus_usenix26.pdf) | [CVE-2025-54509](https://www.cve.org/CVERecord?id=CVE-2025-54509) | 4.0 | Medium |
| [BreakFAST](https://xca-attacks.github.io/breakfast/breakfast_oakland26.pdf) | [CVE-2025-61972](https://www.cve.org/CVERecord?id=CVE-2025-61972)| 4.2 | Medium |
| [BadRAM](https://badram.eu/badram.pdf)| [CVE-2024-21944](https://www.amd.com/en/resources/product-security/bulletin/amd-sb-3015.html)| 5.3 | Medium |
| [BreakFAST](https://xca-attacks.github.io/breakfast/breakfast_oakland26.pdf) | [CVE-2025-61971](https://www.cve.org/CVERecord?id=CVE-2025-61971)| 5.9 | Medium |
| [Fabricked](https://xca-attacks.github.io/fabricked/fabricked_usenix26.pdf) | [CVE-2025-54510](https://www.cve.org/CVERecord?id=cve-2025-54510)| 5.9 | Medium |
| {{Intra-handshake.fail}} | {{CVE-2026-33697}} | 7.5 | High |
| {{EarlyAttestationBleed}} | {{CVE-2026-92701}} | 9.1 | Critical |
| {{EarlyAttestationBleed}} | {{CVE-2026-92702}} | 9.1 | Critical |
| {{EarlyAttestationBleed}} | {{CVE-2026-100833}} | 9.6 | Critical |
| {{EarlyAttestationTschuess}} (EAT) | {{CVE-2026-100835}} | 9.1 | Critical |
| {{EarlyAttestationTschuess}} (EAT) | {{CVE-2026-112377}} | 9.1 | Critical |
| {{EarlyAttestationTschuess}} (EAT) | {{CVE-2026-108362}} | 9.1 | Critical |
| {{EarlyAttestationTschuess}} (EAT) | {{CVE-2026-108265}} | 9.1 | Critical |
| {{EarlyAttestationTschuess}} (EAT) | {{CVE-2026-108266}} | 9.1 | Critical |
| {{EarlyAttestationTschuess}} (EAT) | {{CVE-2026-108267}} | 9.1 | Critical |
| {{EarlyAttestationTschuess}} (EAT) | {{CVE-2026-108268}} | 9.1 | Critical |
| {{EarlyAttestationTschuess}} (EAT) | {{CVE-2026-108269}} | 9.1 | Critical |
{: title="Comparison with other vulnerabilities in confidential computing literature"}

The comparison of the above with CVSS up to **10.0** for early attestation ecosystem indicates that it is not mature yet compared to the rest of the confidential computing stack, and is potentially one of the weakest links in the overall ecosystem.

# More CVEs

Further code review and formal analysis has led to the following potential CVEs for early attestation ecosystem (currently under review and disclosure):

| CVSS | Severity | Number of CVEs |
|---|---|---|
| 9.0–10.0 | Critical | 3 |
| 9.8 | Critical | 1 |
| 8.7 | High | 1 |
| 7.8 | High | 2 |
| 7.6 | High | 1 |
| 7.5 | High | 1 |
| 7.4 | High | 12 |
| 6.5 | Medium | 8 |
| 6.3 | Medium | 9 |
{: title="Expected CVEs for early attestation ecosystem under review"}

These are preliminary estimates of scores, not final assigned score. They are still under review.

Note that within each column, the 9.0–10.0 row excludes entries listed separately with exact scores. Each record is counted once per column.

# Archived/Mitigated Implementations

The following early attestation implementations were vulnerable and have been **archived** or moved to **post**-handshake attestation:

- [CCC Attestation SIG](https://github.com/CCC-Attestation)'s adopted project [intra-handshake attestation](https://github.com/ccc-attestation/attested-tls-poc): declared [vulnerable to relay attacks](https://github.com/CCC-Attestation/attested-tls-poc/pull/58) and **archived**
- [Cocos AI <= v0.8.2](https://github.com/ultravioletrs/cocos): {{GHSA-Cocos-AI}}  [**Severity = HIGH (CVSS 7.8)**], {{CVE-2026-33697}} and {{EUVD-2026-16488}} [**Severity = HIGH (CVSS 7.5)**]; **migrated** to post-handshake attestation since v0.9.0
- [Privasys rustls <= privasys-v0.2.0](https://github.com/Privasys/rustls): {{GHSA-Privasys-rustls}} and {{CVE-2026-108266}} [**Severity = CRITICAL (CVSS 9.1)**], **archived** and Privasys migrated to post-handshake attestation
- [Privasys go <= privasys-v0.3.0-go1.26.5](https://github.com/Privasys/go): {{GHSA-Privasys-go}} and {{CVE-2026-108267}} [**Severity = CRITICAL (CVSS 9.1)**], **archived** and Privasys migrated to post-handshake attestation

If you are aware of any other early (intra-handshake) attestation implementation not covered in the papers {{Intra-handshake.fail}} and {{EarlyAttestationTschuess}}, please let us know so that we can check and responsibly disclose the vulnerabilities to them.

See {{AVD-2026-145829}}, {{GHSA-cfr4-mrfp-44px}}, and {{EarlyAttestationTschuess}} for the details on implementations that we believe to be potentially vulnerable at the time of writing.
Readers are encouraged to perform their own judgement.
Any corrections to the draft are welcome at [https://github.com/muhammad-usama-sardar/intra-handshake-fail](https://github.com/muhammad-usama-sardar/intra-handshake-fail).

# Vulnerable Protocol Specifications
At least the following protocol specifications with intra-handshake attestation *path* are vulnerable to {{CVE-2026-33697}} and {{EUVD-2026-16488}}:

- {{I-D.fossati-tls-attestation-09}}: symbolic proof of insecurity {{EarlyAttestationTschuess}}; {{I-D.fossati-tls-attestation-10}} **withdrawn** after the CVE
- {{I-D.ritz-seat-facts}}: symbolic proof of insecurity; draft **archived**
  - violates G3 property in our analysis
  - unnecessary complexity is itself a security concern
- {{I-D.fossati-seat-early-attestation}}: symbolic {{EarlyAttestationTschuess}} and (paper-and-pen-based) computational proof of insecurity (originally done for -04 and applies also to -06, -07, -08, and -09)
  - As a SEAT WG participant pointed out, please note that both {{CVE-2026-33697}} and {{EUVD-2026-16488}} contain a link to {{GHSA-Cocos-AI}} that contains a link to {{SEAT-vulnerability-report}} that contains the G3 property (cf. {{sec-corr-goals}}) that this draft does not satisfy.
  - Some WG participants successfully reproduced the vulnerability by substituting the right value of `rdata` in the shared formal model {{Intra-handshake.fail-repo}} that led to the CVE.
  - An informal reasoning is that binder is not **directly** derived from any **shared secret** in this draft.
  - **Unnecessary complexity** is itself a security concern.

| Spec | Status |
|---|---|
| {{I-D.fossati-tls-attestation-10}} | Withdrawn |
| {{I-D.ritz-seat-facts}} | Archived |
| {{I-D.fossati-seat-early-attestation}} | Vulnerable |
{: title="Summary of vulnerable early attestation drafts"}

# Binding Levels
{: #sec-binding-levels }
1. DH shared secret (`gxy`) used as shared secret between client and server
2. Handshake traffic key (`htsc`) used for encryption of handshake messages
3. Application traffic key (`atsc`) used for encryption of application data

Please see Sec. 6.2 of {{Intra-handshake.fail}} and {{EarlyAttestationTschuess}} for details.

In early attestation, Evidence must be conveyed before the server Finished message, and no later carrier is available: SEAT charter precludes modification of the TLS protocol, so no new handshake message can be introduced to convey Evidence after server authentication. Hence, level 3 may not be achievable in early attestation alone without additional assumptions within the scope of SEAT charter.

# Security Properties (Correlation Goals)
{: #sec-corr-goals }
We consider TLS Server as RATS Attester, which is typical in confidential computing.

1. Correlation of Evidence to a DH Shared Secret (G1)
2. Correlation of Evidence to Client’s Handshake Traffic Key (G2)
3. Correlation of Evidence to Client’s Application Traffic Key (G3)

Please see Sec. 6.3 of {{Intra-handshake.fail}} and Sec. 6.2 {{EarlyAttestationTschuess}} for details.

# Main Results

- The analyzed binding mechanisms and the corresponding implementations of intra-handshake attestation are vulnerable to relay attacks.
- Early exporter helps achieve level 1 binding.
- Our proposed mechanism helps achieve level 2 binding.
- It may not be possible to achieve level 3 in intra-handshake attestation alone without additional assumptions.

| Property                   	        | Mechanism #1,2,4,6 | Mechanism #3,5,7 | Proposed mechanism |
| :--                		              | :--    | :--   | :--   |
| G1 : Correlation of Evidence to `gxy` | ❌     | ✅    | ✅    |
| G2 : Correlation of Evidence to `kch` | ❌     | ❌    | ✅    |
| G3 : Correlation of Evidence to `kc`  | ❌     | ❌    | ❌    |
{: title="Main results"}

Please see Sec. 7.1 and Figure 5 of {{Intra-handshake.fail}} for details of attacks.


The proposed mechanism uses the binder `rdata = (ar, cb, pubEK)` in `proposal/tls-lib-simple.pvl`, where `hs` is the TLS 1.3 Handshake Secret, `log_SH` is the ClientHello...ServerHello transcript, and `ar` is the attestation nonce; `cb = kdf_exp(hs, log_SH)` replaces the early exporter used by binder3. This construction is described in Sec. 7.2 of {{Intra-handshake.fail}}.

## Expected Results



| No. | Binding mechanism | Artifacts | Expected results |
|---|---|---|---|
| 1. | Client’s TLS nonce | [binder1](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder1/) | [binder1](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder1/log.txt) |
| 2. | Client’s attestation nonce | [binder2](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder2/) | [binder2](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder2/log.txt) |
| 3. | Early exporter | [binder3](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder3/) | [binder3](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder3/log.txt) |
| 4. | Server’s public key | [binder4](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder4/) | [binder4](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder4/log.txt) |
| 5. | Combination of #2 and #3 | [binder5](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder5/) | [binder5](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder5/log.txt) |
| 6. | Combination of #2 and #4 | [binder6](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder6/) | [binder6](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder6/log.txt) |
| 7. | Combination of #2, #3, and #4 | [binder7](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder7/) | [binder7](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/binder7/log.txt) |
| 8. | Proposed | [proposal](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/proposal/) | [proposal](https://github.com/muhammad-usama-sardar/intra-handshake.fail/tree/main/proposal/log.txt) |
{: title="Expected results"}

# Implications of Findings

## Implications of Findings for IETF SEAT WG
Our analysis suggests the following:

- In our analysis, {{I-D.fossati-seat-expat}} alone (without early attestation) can achieve level 3 binding.
- Post-handshake attestation requires one additional round trip, in which the Verifying Relying Party conveys the attestation nonce and receives Evidence in return. This is cheaper than re-establishing the connection for each attestation, and it is the only placement that correlates Evidence to an already authenticated peer.
- The research suggests that recent hybrid proposals (combination of intra-handshake attestation and post-handshake attestation) {{I-D.fossati-seat-early-attestation}} and {{I-D.ritz-seat-facts}} may add **unnecessary complexity** of intra-handshake attestation without adding any security benefit compared to {{I-D.fossati-seat-expat}}. From all the discussions at several forums, we are not aware of any **security property** that hybrid proposals can achieve that {{I-D.fossati-seat-expat}} alone cannot achieve.
- As demonstrated by our symbolic analysis using ProVerif, the protocol specifications {{I-D.fossati-seat-early-attestation}} and {{I-D.ritz-seat-facts}} remain vulnerable to vulnerability class of {{CVE-2026-33697}}. We have also proved that {{I-D.fossati-seat-early-attestation-04}} and {{I-D.fossati-seat-early-attestation}} violate the security theorems in the computational model.

## Implications of Findings for IETF LAKE WG
- Similar problems occur for protocol specification [lake-ra](https://datatracker.ietf.org/doc/draft-ietf-lake-ra/).

## Implications of Findings for IETF TLS WG
- {{I-D.fossati-tls-attestation-09}} is vulnerable to {{CVE-2026-33697}}. Thankfully, the authors have withdrawn {{I-D.fossati-tls-attestation-10}}.
- Remote attestation *within* the handshake is very dangerous, since to our knowledge, it leads to some of the highest scored published vulnerabilities in confidential computing literature (see {{sec-cvss-scores}}). For reference, **Heartbleed** was **7.5 CVSS**.

~~~
Given the high- and critical-severity vulnerabilities in the early
attestation ecosystem, we recommend that the developers and
maintainers of intra-handshake attestation urgently move to
{{I-D.fossati-seat-expat}}.
~~~

## Implications of Findings for Agent2Agent
The findings of published CVEs/GHSAs up to 10.0 (presented in {{sec-credits}}) show that intra-handshake attestation can introduce significant security risks for AI agents when relied upon as a security mechanism.

Attestation can provide evidence about an agent’s technical state, but such evidence should not be equated with governability. For a relying party, governability also depends on whether the agent’s identity, authority and permissions remain aligned with the intended interaction, whether responsibility for its actions can be attributed, and whether authorized parties retain the practical ability to intervene effectively and in time. The findings in this draft reinforce that distinction by showing that even the binding between attestation evidence and the intended session can fail. Successful attestation should therefore be treated as one input into governance, rather than as sufficient evidence that an AI agent remains under effective control.

In Agent2Agent interactions, this distinction also matters over time and across delegation chains.
Attestation evidence obtained at one point does not, by itself, establish that an agent's subsequent actions remain within the authority granted for a particular task, that changes in permissions or delegation have been accounted for, or that intervention remains feasible as agents interact.
Relying parties should therefore consider how authorization boundaries, attribution, monitoring, and timely suspension or revocation are maintained throughout the interaction.
For delegated operations, deployments should state where and by when revocation takes effect, and whether work already accepted may still complete.
For example, the party authorized to intervene could check a status record for the delegated authority showing which enforcement points have confirmed revocation, when each applied it, and where confirmation is still pending.
The record could also indicate whether work already accepted or passed on to another service can still proceed, and flag any cases where this is unknown.
If confirmation is overdue, the deployment should specify who follows up and which dependent actions, if any, must wait until enforcement status is known.

Even if revocation takes effect within the stated time, it may come too late to prevent an irreversible action.
Deployments should specify in advance when an agent may act immediately within its authority and when human review is required, weighing the risk of acting against the risk of delay.
Valid authority does not, by itself, establish that the principal intended an action, because an agent can act within its authority on instructions embedded in content it processes, such as a message or web page.
While review is pending, the agent should pause the task.
The agent may take a step only if it is reversible, policy explicitly permits it, and the reviewer can still prevent the proposed action and its irreversible effects.
If handing the task to another service would leave no further opportunity to prevent the action, the handoff should proceed only after the required checks have passed.
Human approval should be obtained through a channel that the requesting agent cannot operate; a click in a browser session the agent controls does not establish that a person approved.
The description shown to the reviewer should be derived from the action to be executed and make its material scope, effects, limits and uncertainties clear, with any text supplied by the agent identified as unverified.
Where human approval is required, the relying party should check before execution or irreversible handoff that the approval still covers the proposed action in light of any material changes since review.
If the relying party cannot establish that the approval still applies, it should pause the action for reassessment.
By default, an approval should cover at most one execution of the action across all attempts and paths combined.
Each additional execution should require fresh approval unless the reviewer explicitly authorized repetition and that execution falls within the approved limits.

For example, approval to send a document only to the members of a group at review time does not cover a new member, even if that member is authorized to receive it.
If the reviewer explicitly approved delivery to whoever belongs to the group at delivery time, a membership change alone need not trigger another review.
An existing member can also lose authorization to receive the document without leaving the group.
At the last opportunity to stop delivery, the service controlling release should check that the approval covers the actual recipients and that each is still authorized to receive the document.
A check performed immediately before disclosure does not, by itself, establish that the underlying authorization information accurately reflects the recipient's current entitlement.
If the service cannot establish both conditions for a recipient at disclosure, it should withhold the document from that recipient.
It may still deliver to other recipients only if the approval and applicable policy permit separate deliveries and the service establishes both conditions for each of them.

For a deterministic release check, a proof of correct execution can establish the decision for the committed inputs but cannot by itself show that the service enforced that decision.
The relying party should pause any irreversible handoff to another service unless it can establish that the service will enforce both conditions on every delivery path, including retries and alternate routes, taking account of changes up to the point of disclosure.

Suppose a security advisory calls into question the binding between Evidence and the TLS connection over which a service obtained a recipient list.
The relying party should be able to identify each delivery that relied on that binding, including work queued or passed to other services.
{{fig-delivery-reassessment}} illustrates how the service could reassess a delivery before release or retry.
For a group, apply the figure to each recipient's delivery only if both the approval and applicable policy permit separate deliveries.
The service can then reassess a pending delivery to B without repeating a completed delivery to A.

~~~
   Proposed delivery or retry        Later advisory
          |                          Trace affected deliveries.
          |                                |
          +--------------------------------+
          v
   Has this delivery already occurred
   or become impossible to stop? -- Yes --> Do not retry.
          | No or unknown                   Assess the impact.
          v
   Is delivery still pending and
   preventable on every path? -- No or unknown --> Escalate.
          | Yes                                    Request a hold
          |                                        on every path.
          |                                        Check status.
          |                                        Do not retry.
          v
   Does delivery rely on a disputed
   binding between Evidence and
   an earlier TLS connection? ----- No ---------------------------+
          | Yes or unknown                                        |
          v                                                       |
   Request a hold on every path.                                  |
   Has each service confirmed                                     |
   that its hold still covers                                     |
   this delivery? ------------- No or unknown --> Escalate.       |
          | Yes                                   Do not resume.  |
          v                                                       |
   Attestation on a new connection alone cannot establish         |
   the origin of the earlier list.                                |
   Has the designated reviewer independently                      |
   verified the list? --------- No or unknown --> Keep delivery   |
          | Yes                                   on hold.        |
          +<------------------------------------------------------+
          v
   At the last point of control, is the recipient still
   authorized, does the approval apply, and are all release
   conditions met on every path?
          |
          +-- No or unknown --> Withhold if still possible.
          |                     Recheck delivery status.
          v Yes
   Release within the approved scope.
~~~
{: title="Reassessing document delivery" #fig-delivery-reassessment}

A hold confirmation indicates that a service paused the identified delivery, which may resume later if the release conditions are met.
Verification of the recipient list does not, by itself, lift an existing hold or override a revocation.
If responsibility or routing changes, the party authorized to intervene should verify that the hold still covers the same delivery on every path that could complete it.
This includes any previous path that remains active.
If any required confirmation is missing, assume delivery may still proceed, escalate, and do not resume or retry.
If it is too late to stop delivery, assess the impact and follow the applicable incident procedure.

Record the observed delivery status separately from the decision to request a hold and from each service's confirmation.
When more than one path or attempt can complete the same delivery, link each observed outcome at the relevant delivery boundary to the path and an attempt identity unambiguous in its applicable scope, where the link is established.
If delivery is confirmed but the path or attempt is uncertain, retain the confirmed delivery status and record that uncertainty separately.
If delivery status is unknown, record that uncertainty, escalate, and do not retry.

The designated reviewer could, for example, confirm the exact list with its authorized source.
The reviewer can link the reassessment to the original decision and record who decided, when, on what evidence and why, along with the outcome and the status of each hold.

These are operational governance considerations, not additional security properties established by the formal analysis in this draft.

### Identity of the AI Agent

A relying party that can identify an agent still has to establish who authorised the agent to act, whether that authority covers the specific action, and whether the authority still holds when the action is performed. Attestation Evidence and the Attestation Results a Verifier produces from it {{RFC9334}} describe the platform and workload the agent runs on and do not by themselves establish the principal's delegation for this action. Early attestation can leave a relying party holding valid Evidence from a genuine platform for an agent its principal never authorised, one that has gone beyond the authority granted, or one whose authority was withdrawn after attestation. {{I-D.morrison-acts-for-05}} illustrates some of these checks for an agent signing in to a website on behalf of a person: its pass names the person by an identifier specific to that website and the agent as actor in the sense of Section 4.1 of {{RFC8693}} and carries the limits the person set. Where policy also requires the person's acknowledgement of a specific operation, the relying party needs separate evidence of that acknowledgement. Once the issuer records withdrawal, it stops issuing passes for that grant. A pass already issued can remain valid until its expiry, at most 300 seconds after withdrawal was recorded. The profile is single-hop, leaves out how the person grants authority to the agent and makes no use of platform attestation. The profile adds no security property to the formal analysis in this draft.

### Verifiable Execution as Defense in Depth

Attestation Evidence, even when correctly bound to the connection and to the hardware, establishes the state of the platform at attestation time; any inference that a specific output came from a specific program and input still rests on trusting that platform and its attestation chain. Where the integrity of a deterministic output matters to the relying party, deployments can complement attested channels with a succinct proof of correct execution, such as a STARK proof {{STARK}}. Such proofs can also be used without a TEE when confidentiality of the input against the executor is not required, or when the party that holds the input generates the proof itself.

In the paired pattern, the relying party commits to its input with fresh randomness r of fixed length, c = H(x \|\| r), before sending x and r over the attested channel together with a fresh challenge. The remote service computes y = P(x) and returns y together with a proof that y is the output of program P on an input opening c, bound to the identifier of P, c, y, and the challenge. The relying party verifies the proof against these values and acts on y only if verification succeeds. Proof verification establishes only that P produced y on the committed input, not that acting on y is authorized; where the action relies on an agent's authority or delegation, the relying party still has to check at that point that the authority covers the action and has not been withdrawn (see {{implications-of-findings-for-agent2agent}} and {{identity-of-the-ai-agent}}).

The two mechanisms cover different properties:

* Attested TLS, with the binding rules discussed in this draft, aims to protect the confidentiality of x and y by releasing x only over an encrypted channel bound to the intended TEE, conditional on TEE isolation and the attestation TCB.

* The execution proof protects the integrity of y. Verification does not depend on the hardware vendor's attestation infrastructure or on the party supplying reference values, which otherwise remain inside the relying party's TCB. For integrity, the trusted base shifts to the agreed identifier of P and the proof verifier.

If attestation fails open, for example through a relay, a diversion, or a verifier that accepts invalid Evidence, confidentiality of x and y is lost and the mitigations in this draft remain necessary. However, a forged or altered y fails proof verification, so the relying party does not act on it. STARK proofs rely on symmetric hash-based assumptions rather than algebraic hardness assumptions, require no trusted setup, and are considered plausibly post-quantum secure, which matters for evidence that must remain checkable over long periods. Where a proof travels over a channel that may be compromised, or is checked later by a third party, a zero-knowledge STARK proof reveals no additional information about x beyond what can already be inferred from y and the other public inputs (such as c, the identifier of P, and the challenge).



This pattern has preconditions. It applies to deterministic programs over committed inputs; a program that reads server-side state needs that state committed and bound into the proof, or an attacker outside the TEE can supply false state and still produce a valid proof. For stateful programs, binding the state commitment into the proof is not sufficient on its own: the relying party also needs an expected commitment, or a rule for accepting one, that is authenticated independently of the prover. Where state freshness matters, the relying party checks the commitment against that rule (for example, signed commitments with version or expiry bounds, or a transparency log), since a fresh challenge establishes freshness of the request, not of the state. Proof generation adds latency and cost: it is practical today for tools, policy checks, and verifier logic, while proving full model inference remains expensive. The proof shows that P was executed faithfully, not that P is the right or bug-free program, so the identifier of P still has to be agreed out of band. These are deployment considerations, not additional security properties established by the formal analysis in this draft.


### Authority and Decision Evidence at Dispatch

Attestation Evidence and execution proofs describe the agent and what ran on committed input. They do not establish that the principal authorised this particular action, that the delegation covers its parameters, or that the authority still held when the action was dispatched. The relying party needs evidence of the authorisation decision at the point where the action is committed.

Two objects should be kept separate: the agent identity, which names the agent and its principal or controller, and the delegation, which states what that controller has permitted the agent to do (see {{identity-of-the-ai-agent}}). Delegation narrows: each step in a chain has to fall within the authority of the party that issued it, and authority read from different chains is not pooled. Where policy requires several authorities for an action, each required chain has to authorise that action in full. A wider authority cannot be assembled by combining narrower grants. Where it is genuinely needed, it comes from a new delegation by a party that already holds the wider scope.

Where multiple distinct approvers are required, a second signature or a different key identifier over the same record does not by itself show that a second person approved. The authority record names the appointment list that binds each signing key to a person, the version of that list, and its age, and it establishes the approvers' distinct authorised identities in the appointment scope that applies. With all other gates satisfied, a current list that supports the appointments permits this check to pass. When authority cannot be established, dispatch is withheld and the record distinguishes the reason: positive evidence of denial or withdrawal is recorded separately from a known expired state and from unavailable or insufficient evidence, so a later reliance appraisal can apply the receiver-side verdicts and reliance record ({{receiver-side-verdicts-and-reliance-records}}) without treating every withheld dispatch as positive evidence against reliance.

Before dispatch, the enforcement point checks the authority against the exact proposed action: the principal, the agent and its delegation chain, the target resource, the permitted operation and limits, the expiry, and the revocation state. The decision is bound to a digest of the action parameters, so an approval for one request does not cover a modified request. Where a separate approval is required, the enforcement point compares the exact action against authenticated evidence of that approval, not merely a digest of the request in its own decision record. It establishes that the approval and the underlying entitlement remain applicable at the last point where the irreversible effect can still be prevented, including retries or alternate routes. A recent read of the authority state does not by itself establish the currency of the underlying entitlement. If these conditions cannot be established, the action is withheld and reassessed. Where the authority state was read from a status source, the decision records the time of the read and the maximum age it accepts. If the state cannot be confirmed within that age, the action is withheld and the record distinguishes an expired state from unavailable or insufficient evidence. During a long-running action the authority is checked again at the next enforcement point. A revocation stops subsequent steps that still require the revoked authority from its effective time; the record establishes the decision and its effective time, while whether a given path enforced it and what effect had already committed are separate observations.

The decision is emitted as a signed, content-addressed record, the Portable Proof record model used for authority decisions and receipts. The record names the authority checked, the action digest, the decision, and a typed reason where it refuses. When a reason code covers several grounds, the relying party checks the decision record and any authenticated evidence bound to that decision. If these do not establish which grounds the service relied on, the relying party reports the refusal and leaves the specific grounds undetermined. The signature sits outside the content hash, so a relying party or later auditor can verify the record offline without contacting the issuer, and a key can be rotated or replaced without changing the content identifier. Retaining the content identifier after re-signing does not by itself establish that the signing key was authorised at the recorded decision time; offline appraisal relies on authenticated key history or other applicable trust evidence. A principal is identified by an identifier specific to the relying party, and an agent or root authority by its key, such as a wallet address or a public key thumbprint, rather than by an unverified label. Where privacy requires unlinkability, other stable identifiers or keys disclosed by the decision evidence are considered as well.

A valid signature shows which key signed the record. It does not show the state of the service holding that key at the time. Where that state matters, the record can reference, by digest, an Attestation Result {{RFC9334}} for the signing service. The relying party checks that the Attestation Result comes from a Verifier it accepts, was current at the recorded decision time, and covers the key that signed the record; Evidence bound only to a TLS connection does not cover a separate signing key. If the record has been re-signed, a relying party assessing the original signing service's state establishes which key signed the record originally and checks that the Attestation Result covers that key. The signer's state is recorded apart from the signature result, using the verdicts in {{receiver-side-verdicts-and-reliance-records}}: NOT EVALUABLE if the Attestation Result is missing or a check cannot be completed, STALE if it had expired. An acceptable result does not show that the decision was right or that the action took effect.

The decision record establishes that a check was made and what it decided. It does not by itself establish that every execution path enforced that decision. The deployment has to ensure that no path bypasses the enforcement point, and the record covers only the path on which it was produced.

An executable suite covering selected checks in this section, with eight cases, a script that verifies every disclosed envelope offline, and a hosted-service reproduction kit that runs the same cases under an operator's own account and keys, is in the Portable Proof authority-at-dispatch packet at https://github.com/proofable/docs/tree/de8e84253aee9d342bd9d7c425454a135fc5205b/public/evidence/aaif/authority-at-dispatch/2026-11-23-suite-c2.

### Receiver-Side Verdicts and Reliance Records

Attestation validity and justified reliance are different questions.
Evidence can verify while the binding it proves is weaker than the
reliance placed on it, while the authority behind it is unknown or
withdrawn, while reference values are missing, or while revocation
information is too old to trust. Section 14 notes that attestation is
not governability; this section makes the receiving party's decision
recordable, so that a later reader can tell these situations apart
without asking the party that decided.

A relying party SHOULD record, for each reliance decision, a verdict
from the following set, together with the reason codes and evidence
references that produced it:

- **ALLOW** — the evidence, binding level, authority, and freshness
  all support the reliance actually placed on them, and no condition
  or human decision is outstanding.
- **ALLOW_CONDITIONAL** — reliance is supportable only under a named
  condition whose receipt is not yet present (for example, a Level 2
  binding relied on as Level 2, with a post-handshake confirmation
  still to arrive). This verdict is not partial permission for an
  irreversible step: while the condition is outstanding, only
  reversible, logged preparation is in scope, and no effect token
  (see Stacked gates below) is issued. When the matching receipt arrives
  and no other gate is outstanding, the verdict becomes ALLOW; a receipt
  that does not match is REFUSE. A Level 2 reliance does not remain
  conditional once the required matching receipt is present.
- **ESCALATE** — the evidence is complete, but policy requires a
  named human to decide, within a stated deadline. ESCALATE is not a
  statement that evidence is missing; if the reviewer or the deadline
  is not named, the verdict is NOT EVALUABLE instead.
- **STALE** — the material was once usable but is no longer current:
  evidence past its validity, a revocation cache older than its bound,
  an expired qualification required for the reliance, or a decision deadline that has
  passed. A timeout MUST NOT be recorded as, or converted into, an
  automatic ALLOW.
- **NOT EVALUABLE** — the receiver cannot establish what it would be
  relying on: reference values missing, authority unknown, verifier
  unreachable, evidence incomplete, a required binding level above the
  level actually proven (without a false claim), or a condition or
  reviewer left unnamed. Missing evidence MUST NOT be recorded as a
  pass, and MUST NOT be conflated with positive evidence against
  reliance, because the remedy differs: supply the missing material.
- **REFUSE** — positive evidence against reliance: authority
  withdrawn, a withdrawn qualification required for the reliance, a
  binding claim exceeding the level proven (including
  relayed evidence from another machine presented as local), a
  condition receipt that does not match its condition, or a human
  denial at any point.

When several verdicts apply, the recorded verdict is the first in
this priority order:

    REFUSE > NOT EVALUABLE > STALE > ESCALATE >
    ALLOW_CONDITIONAL > ALLOW

#### The reliance record

The record states, at minimum: the subject and session the decision
was bound to; the binding level proven and the level relied on; the
evidence appraised, by digest; what was missing, stale, negative, or
incomplete; the authority and reference-value sources consulted and
their age; the verdict and reason codes; and the time of decision.
The original attestation result and the reliance decision are
recorded separately: a valid result does not by itself establish
that reliance was justified, and a decision not to rely does not
rewrite the result. Attribution is unchanged in either case.

Qualification is part of the record, not an assumption. The verifier,
reference-value provider, and platform each have a qualification
state (current, expired, withdrawn, unknown) with its own validity
window. A withdrawn qualification required for the reliance is positive
evidence against that reliance (REFUSE); an expired qualification is
STALE and an unknown qualification is NOT EVALUABLE, subject to the
stated verdict priority. This holds even when the Evidence itself
verifies.

Re-evaluation does not overwrite history. When new evidence arrives —
for example, post-handshake (expat) confirmation after an
intra-handshake decision — the receiver records a new verdict linked
to the previous one, stating what changed. A decision that was
NOT EVALUABLE can become ALLOW on the new material while the earlier
record remains readable as it stood.

#### Stacked gates and the commit point

A condition and a human decision can be outstanding at the same time.
In that stacked case the verdict is ESCALATE, not
ALLOW_CONDITIONAL: the human gate dominates, and conditional release
is never reached while a person still has to decide. The transitions
follow from the priority order. If the condition receipt arrives
first, the verdict remains ESCALATE. If the human approves first, it
drops to ALLOW_CONDITIONAL. When both are satisfied, it becomes
ALLOW. A denial at any point is REFUSE, and a passed deadline is
STALE.

Neither pending gate permits an irreversible step. The mechanism is
an effect token: a capability that the execution gateway checks at
the commit point against every gate — condition receipt present and
matching, named reviewer approval recorded, evidence still fresh.
While any gate is pending, no token is issued and only reversible,
logged preparation is in scope. An already-issued token does not
establish that the gates remain satisfied. At commit the gateway
should establish that the required approvals and other gates still
hold, and withhold the effect if it cannot establish this. Prevention
depends on enforcement at every active path before the irreversible
effect.

Acknowledging a withdrawal request does not establish that release was
prevented. The service should distinguish receipt of the request,
enforcement on every active delivery path, and the observed outcome for
each recipient.

#### Worked rows

The following rows illustrate the mapping; a machine-readable vector
set accompanies this contribution so other implementations can check
their reading row by row.

| Situation | Verdict |
|---|---|
| Level 3 claimed, only intra-handshake binding proven | REFUSE |
| Level 1 proven, Level 2 relied on, no false claim | NOT EVALUABLE |
| Level 2 proven and relied on as Level 2, confirmation pending | ALLOW_CONDITIONAL |
| Post-handshake G3, fresh, authority covers | ALLOW |
| Evidence valid, authority withdrawn / unknown | REFUSE / NOT EVALUABLE |
| Evidence expired, or revocation cache stale | STALE |
| Reference values missing, or verifier unreachable | NOT EVALUABLE |
| Condition receipt missing and human decision pending | ESCALATE |
| Human approves, receipt still missing | ALLOW_CONDITIONAL |
| Both gates satisfied | ALLOW |
| Denial at any point; receipt mismatch | REFUSE |
| Deadline passes while gates pending | STALE |
| Re-evaluated on new expat evidence | new verdict, prior preserved |

# Technical Details

## Tool
We use state-of-the-art symbolic security analysis tool [ProVerif](https://ieeexplore.ieee.org/document/9833653) for the specification of the protocols.

## Modeling

The formal model uses the [fixed version of diversion attacks in intra-handshake attestation](https://github.com/CCC-Attestation/formal-spec-id-crisis/tree/main/TLS-a/fix) from our previous work as the starting point to focus on relay attacks in intra-handshake attestation in this work.
The rationale is that we consider it more useful to show the added value of this contribution to the community by using the [fixed version of diversion attacks in intra-handshake attestation](https://github.com/CCC-Attestation/formal-spec-id-crisis/tree/main/TLS-a/fix) as the baseline, rather than showing the same diversion attacks from {{ID-Crisis}}, and the discovered CVE ({{CVE-2026-33697}}) -- which the previous analysis could not find -- practically demonstrates the added value.
This modeling choice makes it clear that even with the diversion attacks fixed, high-severity relay attacks would still remain in intra-handshake attestation.

Note: Similar to the [fixed version of diversion attacks in intra-handshake attestation](https://github.com/CCC-Attestation/formal-spec-id-crisis/tree/main/TLS-a/fix) from our previous work, we model non-PSK-based handshake.
From {{ID-Crisis}}:

> For modeling TLS 1.3, we consider handshakes based on Diffie-Hellman over either finite fields or elliptic curves, represented as (EC)DHE. This is because we are unaware of any publicly available specification or implementation of attested TLS with PSK-based handshakes.

While it would be nice to model PSK-based handshake, the rationale is that the correlation properties studied in this work do not necessarily require it.

Note that this scope restriction does not weaken the level 2 limit of early attestation (cf. {{sec-binding-levels}}). In a PSK-based handshake, the client's application traffic key is still derived from a transcript that includes the server Finished message. Evidence conveyed earlier in the handshake can therefore not be correlated to it, so G3 remains unachievable and the level 2 limit holds for PSK-based handshakes as well.

Note: The artifacts consider the case of server authentication only, as client authentication is optional in TLS 1.3. No claims are made about other configurations.

## Properties
Properties in {{Intra-handshake.fail}} are complementary to properties in {{ID-Crisis}}. Sec. 8 of {{ID-Crisis}} mentions:

> We emphasize that both diversion and relay attacks are orthogonal and thus the two works are complementary.

## Technical Vulnerability Report
Technical vulnerability report is available at {{Intra-handshake.fail}}. It is published at ESORICS 2026 {{Intra-handshake.fail.DOI}}.

### Vulnerabilities
Sec. 7.1 of {{Intra-handshake.fail}} and Sec. 7 of {{EarlyAttestationTschuess}} present the technical details with abstract attack traces of the vulnerabilities.

### Mitigations

In each GHSA and paper, we provided mitigations or workarounds. For example:

- Sec. 7.2 of {{Intra-handshake.fail}} presents the technical details of the proposed mitigation.
- Sec. 9 of {{ID-Crisis}} offers 6 solutions.
- Sec. 4 and 5 of {{EarlyAttestationBleed}} offer mitigations.
- Sec. 7 of {{EarlyAttestationTschuess}} offers mitigations.

## Artifacts
Artifacts are available at {{Intra-handshake.fail-repo}} under Apache-2.0 License.
The artifact snapshot used for the results in this revision is commit `57b3001e9f7f0afb0e6325658025bdff829adc02` of {{Intra-handshake.fail-repo}}.

# Media Coverage
{: #sec-news }

Several cybersecurity and media professionals and bloggers have covered the vulnerabilities to protect the community from the harm of early attestation.

## EarlyAttestationResearch (EAR)

- [I Love PETS](https://i-love-pets.github.io/pet-patterns/confidential-inference/#remote-attestation-and-channel-binding)
- [Freenode: Early attestation flaws push off-handshake](https://www.freenode.com/article/early-attestation-flaws-push-vendors-off-handshake-time-proofs)
- [Digest 1297](https://www.freenode.com/digest/1297)
- [Digest 1307](https://www.freenode.com/digest/1307)
- [Digest 1316](https://www.freenode.com/digest/1316)
- [Digest 1325](https://www.freenode.com/digest/1325)
- [Digest 1334](https://www.freenode.com/digest/1334)
- [Digest 1351](https://www.freenode.com/digest/1351)

## EarlyAttestationTschüss (EAT)

{{EarlyAttestationTschuess}}

- [Freenode: Early attestation losing deployments](https://www.freenode.com/article/early-attestation-is-losing-deployments-not-the-proof)
- [Freenode: Early attestation broken](https://www.freenode.com/article/formal-analysis-early-attestation-broken-spec-author-says-prove-it)
- (Chinese) [KK Security Talk](https://mp.weixin.qq.com/s/dWq3C4iisYNpgLogz7za-g)
- (Chinese) [Security 114](https://www.anquan114.com/archives/7472)
- (Chinese) [cn-sec](https://cn-sec.com/archives/5584496.html)
- [al-ice.ai](https://al-ice.ai/posts/2026/10/privasys-ra-tls-five-cves-channel-binding-self-disclosure/)
- [freenode digest 766](https://www.freenode.com/digest/766)
- [NHI Management Group](https://nhimg.org/articles/attested-tls-relay-flaws-show-where-confidential-computing-binding-fails/)
- [NHI Forum](https://nhimg.org/community/nhi-breaches/attested-tls-relay-attacks-what-do-security-teams-need-to-change/)


### AVD-2026-145829

{{AVD-2026-145829}}

- [Alibaba Cloud Vulnerability Database](https://avd.aliyun.com/detail?id=AVD-2026-145829)
- [Hackerwire](https://www.thehackerwire.com/vulnerability/CVE-2026-145829/)
- [securityonline](https://securityonline.info/cve-watchtower/cve-2026-145829/)
- [feedly](https://feedly.com/cve/CVE-2026-145829)
- [ismalicious](https://ismalicious.com/cve/CVE-2026-145829)
- [vulnfox](https://vulnfox.ai/en/cve/CVE-2026-145829/)

### CVE-2026-100835

{{CVE-2026-100835}}

- [Threat radar](https://radar.offseq.com/threat/contrast-before-1160-is-susceptible-to-remote-attestation-relay-attacks-cve-2026-100835-3833ee713219f7e3)
- [vulnfeed](https://buttondown.com/vulnfeed/archive/vulnfeed-2-critical-cves-2026-09-27-0400-utc/)
- [ervik](https://www.ervik.as/cves/CVE-2026-100835)
- [securityvulnerability.io](https://securityvulnerability.io/vulnerability/CVE-2026-100835)
- CIRCL's [vulnerability](https://vulnerability.circl.lu/vuln/cve-2026-100835)

### CVE-2026-112377

{{CVE-2026-112377}}

- [shellbulletin](https://shellbulletin.com/section/vulnerabilities/shut-down-ccc-attestation-tls-poc-on-open/)
- [Apple podcast](https://podcasts.apple.com/us/podcast/top-vulnerabilidades-cr%C3%ADticas-20-10-2026/id1877409819?i=1000797192823&l=zh-Hans-CN)
- [Hackerstorm](https://www.hackerstorm.com/nvd/search/cveTestReport.php?id=CVE-2026-112377)

### CVE-2026-108362

{{CVE-2026-108362}}

- [datasafetimes](https://datasafetimes.com/topic/vulnerabilities/cvss-9-1-privasys-ra-tls-clients-0-11-0-fixes/)
- [firewallchronicle](https://firewallchronicle.com/topic/vulnerabilities/privasys-ra-tls-clients-identity-validation-flaw/)
- [Apple podcast](https://podcasts.apple.com/pl/podcast/top-vulnerabilidades-cr%C3%ADticas-13-10-2026/id1877409819?i=1000796060867&l=pl)
- [Phish Herald](https://phishherald.com/topic/vulnerabilities/orgs-face-impersonation-risk-privasys-ra-tls/)

### CVE-2026-108265

{{CVE-2026-108265}}

- [circuitobserver](https://circuitobserver.com/section/vulnerabilities/9-1-cve-allows-relay-attack-on-privasys-enclave/)
- [techwirebeat](https://techwirebeat.com/topic/vulnerabilities/organisations-at-risk-privasys-sgx-apps-face/)
- [acidpeak](https://www.acidpeak.com/product/privasys-enclave-os-mini/)

### CVE-2026-108266

{{CVE-2026-108266}}

- [honeypotdaily](https://honeypotdaily.com/category/vulnerabilities/can-attackers-impersonate-privasys-rustls/)
- [techsecobserver](https://techsecobserver.com/section/vulnerabilities/privasys-rustls-v0-8-1-patches-cve-2026-108266-to/)
- [techsecheadlines](https://techsecheadlines.com/section/vulnerabilities/privasys-rustls-ra-tls-binding-flaw-cve-2026/)
- [cloudsecpulse](https://cloudsecpulse.com/c/vulnerabilities/orgs-at-risk-critical-privasys-rustls-bug/)
- [datasaferadar](https://datasaferadar.com/section/vulnerabilities/privasys-rustls-quote-relay-flaw-bypasses/)

### CVE-2026-108267

{{CVE-2026-108267}}


- [vectorupdate](https://vectorupdate.com/news/vulnerabilities/update-privasys-go-to-v0-5-1-to-stop-attackers/)
- [cloudsecpulse](https://cloudsecpulse.com/c/vulnerabilities/privasys-go-flaw-lets-attackers-relay-attestation/)
- [redteamtribune](https://redteamtribune.com/topic/vulnerabilities/privasys-go-quote-relay-bug-bypasses-attestation/)
- [darkwebdispatch](https://darkwebdispatch.com/topic/vulnerabilities/patch-privasys-go-before-v0-5-1-to-block-critical/)

### CVE-2026-108268

{{CVE-2026-108268}}

- [vulnpost](https://vulnpost.com/news/vulnerabilities/privasys-enclave-os-tls-quote-relay-bug-bypasses/)
- [malwarechronicle](https://malwarechronicle.com/category/vulnerabilities/update-privasys-enclave-os-now-to-block-critical/)
- [avd](https://avd.aliyun.com/detail?id=AVD-2026-108268)
- [bitshieldnews](https://bitshieldnews.com/section/vulnerabilities/9-1-cvss-privasys-enclave-os-critical-flaw/)

### CVE-2026-108269

{{CVE-2026-108269}}

- [cloudsecpulse](https://cloudsecpulse.com/c/vulnerabilities/organizations-at-risk-critical-privasys-ra-tls/)
- [vulnpost](https://vulnpost.com/news/vulnerabilities/privasys-ra-tls-relay-flaw-bypasses-security-in/)
- [netsecobserver](https://netsecobserver.com/news/vulnerabilities/privasys-ra-tls-critical-relay-vulnerability/)
- [datasafetimes](https://datasafetimes.com/topic/vulnerabilities/cvss-9-1-privasys-ra-tls-clients-0-5-0-vulnerable/)
- [sandboxgazette](https://sandboxgazette.com/c/vulnerabilities/how-privasys-ra-tls-clients-let-attackers-spoof/)
- [cloudsecpulse](https://cloudsecpulse.com/c/vulnerabilities/organizations-at-risk-critical-privasys-ra-tls/)
- [redteamlog](https://redteamlog.com/category/vulnerabilities/privasys-ra-tls-fixes-enclave-session-binding/)

## EarlyAttestationBleed

{{EarlyAttestationBleed}}

- [Freenode](https://freenode.net/article/early-attestation-bugs-crack-cocos-ai-and-contrast-tls-claims)
- (German) [Cybersecurity news (CVE-2026-92701)](https://cybersecurity-news.de/cve-2026-92701-trusted-execution-environments-0-8-2/)
- (German) [Cybersecurity news (CVE-2026-92702)](https://cybersecurity-news.de/cve-2026-92702-cocos-ai-0-8-2/)
- (Chinese) [Security 114](https://www.anquan114.com/archives/7429)
- (Chinese) [KK says security](https://mp.weixin.qq.com/s/31Glxqr6ofHylTyrtNsuaQ)
- (Chinese) [Safe Meow Station](https://mp.weixin.qq.com/s/REtESPngXemSro0hjIZyxw)
- (Chinese) [Digital World Information](https://mp.weixin.qq.com/s/864dwIXF5IY04q7ig4uBwg)
- (Chinese) [Shusei Consulting](https://mp.weixin.qq.com/s/864dwIXF5IY04q7ig4uBwg)
- [Freenode 518](https://freenode.net/digest/518)
- [Freenode 571](https://freenode.net/digest/571)
- [Flashbots](https://collective.flashbots.net/t/earlyattestationbleed-paper-review/6054)
- (Japanese) [Rich & Wise with Socrates and Plato](https://www.rich-wise.co.jp/cve-info/cve-2026-92701-intel-tdx%E3%81%AE%E8%84%86%E5%BC%B1%E6%80%A7%E3%81%AB%E3%82%88%E3%82%8A%E3%82%BB%E3%82%AD%E3%83%A5%E3%83%AA%E3%83%86%E3%82%A3%E5%AF%BE%E7%AD%96%E3%82%92%E8%AC%9B%E3%81%98%E3%82%8B/)
- [OpenCVE (CVE-2026-92701)](https://app.opencve.io/cve/CVE-2026-92701)
- [OpenCVE (CVE-2026-92702)](https://app.opencve.io/cve/CVE-2026-92702)
- CIRCL's [vulnerability.circl.lu (CVE-2026-92701)](https://vulnerability.circl.lu/vuln/CVE-2026-92701)
- CIRCL's [vulnerability.circl.lu (CVE-2026-92702)](https://vulnerability.circl.lu/vuln/CVE-2026-92702)
- GCVE's [db.gcve.eu (CVE-2026-92701)](https://db.gcve.eu/vuln/cve-2026-92701)
- GCVE's [db.gcve.eu (CVE-2026-92702)](https://db.gcve.eu/vuln/cve-2026-92702)

### CVE-2026-100833

- [America's Cyber Defense Agency (CISA)](https://www.cisa.gov/news-events/bulletins/sb26-271)
- [Alan Turing Institute](https://github.com/alan-turing-institute/cyber-threat-observatory/blob/main/reports/2026-09-27/TIER_3_CVE-2026-100833.md)
- [Offseq](https://radar.offseq.com/threat/contrast-edgelesssyscontrast-versions-1140-before-1231-generate-runtime-policies-that-fail-to-detect-d602b2a9f5df6321)
- [The Hacker wire](https://www.thehackerwire.com/vulnerability/CVE-2026-100833/)
- [CVE Brief](https://cvebrief.com/cve/cve-2026-100833/)

## Intra-handshake.fail

{{Intra-handshake.fail}}

- [The Register](https://www.theregister.com/security/2026/07/04/confidential-computings-trust-mechanism-is-broken-the-fix-may-not-exist/5266056)
- (Japanese) [BlackHatNewsTokyo](https://blackhatnews.tokyo/archives/119915)
- (Several languages) [Hackernoon](https://hackernoon.com/attested-tls-was-supposed-to-be-the-last-trust-boundary-it-isnt-formal-methods-show-how)
- [Apple podcast](https://podcasts.apple.com/eg/podcast/attested-tls-was-supposed-to-be-the-last-trust/id1698517643?i=1000776623286)
- [Information Security News](https://meterpreter.org/attested-tls-vulnerability-cve-2026-33697/)
- [TheNextGenTechInsider](https://thenextgentechinsider.com/pulse/critical-flaw-discovered-in-confidential-computing-attestation-protocols)
- [DailySecurityReview](https://dailysecurityreview.com/resources/cve-2026-33697-attested-tls-relay-flaw-hits-whatsapp-cocos-ai/)
- [SC World](https://www.scworld.com/brief/confidential-computings-remote-attestation-protocol-may-have-fundamental-flaw)
- [01 Quantum](https://blogs.groupware.org.uk/01-Quantum-Inc/the-handshake-that-cant-keep-its-promise-why-confidential-computings-flaw-changes-the-data-sovereignty-conversation/)
- (Russian) [Security Lab](https://www.securitylab.ru/news/574545.php)
- (German) [blogspan](https://www.blogspan.net/confidential-computing-attestierung-relay-luecke/)
- (Chinese) [Sina](https://finance.sina.cn/tech/2026-07-04/detail-inifscxt9953361.d.html)
- [data4biz](https://data4biz.com/articles/una-falla-rompe-la-fiducia-del-confidential-computing)
- (Russian) [ITSec](https://www.itsec.ru/news/issledovateli-nashli-kriticheskuyu-uyazvimost-v-attested-tls)
- (Chinese) [smzdm](https://post.smzdm.com/p/a82ol990/)
- (Chinese) [donews](https://www.donews.com/news/detail/4/6621022.html)
- (Chinese) [ifeng](https://i.ifeng.com/c/8uUfy0PMmqE)
- [dugganusa](https://www.dugganusa.com/post/confidential-computing-s-whole-pitch-is-trust-the-proof-not-the-cloud-two-years-of-formal-verifi)
- [dugganusa repo](https://github.com/pduggusa/dugganusa-ietf/tree/main/cve-2026-33697-attestation)
- [spoitus](https://sploitus.com/exploit?id=92591A05-07BC-5015-BA3D-B1347B35D684)
- [lavx news](https://news.lavx.hu/article/attested-tls-research-exposes-a-weak-link-in-confidential-computing)
- [sohu](https://www.sohu.com/a/1045865934_122004016)
- (Persian) [news.ditty](https://news.ditty.ir/news/attested-tls-relay-flaw-formal-methods/019f6221-26ca-7293-9ee9-5557b3c0b8f8)
- (Russian) [LiMP VPN](https://limpvpn.com/ru/news/attested-tls-whatsapp-privacy-flaw-2026)
- [daily.dev](https://daily.dev/posts/kI6PoNzPx)
- [warden](https://warden.veritai.ch/news/researchers-find-attested-tls-flaws-that-weaken-confidential-computing-trust-model)
- [GCVE.eu](https://db.gcve.eu/sightings/?query=cve-2026-33697)
- [vuln.lu](https://vulnerability.circl.lu/vuln/CVE-2026-33697#sightings)
- [coderlegion](https://coderlegion.com/24087/intra-handshake-attestation-when-more-security-doesnt-mean-better-security)
- [Anjuna Security](https://www.anjuna.io/blog/attested-tls-flaw-explained)
- [Privasys](https://privasys.org/blog/binding-attestation-to-the-tls-session/)
- [Caution](https://caution.co/blog/steve-attesting-the-session.html)
- [freenode](https://freenode.net/digest/67)
- (Chinese) [csdn](https://blog.csdn.net/weixin_42376192/category_13096766.html)
- [osintsights](https://osintsights.com/confidential-computing-flaws-expose-trust-risks)
- (Turkish) [hardwaremania](https://hardwaremania.com/haber/arastirma-attested-tls-confidential-computing-icin-zayif-kaliyor/)
- [akber](https://akber.com/sovereignty-in-the-cloud-is-an-illusion/)
- [ad-hoc news](https://www.ad-hoc-news.de/wissenschaft/cloud-souveraenitaet-red-hat-startet-reifegrad-assessments-gegen/69691475)
- [AIMultiple](https://aimultiple.com/privacy-enhancing-technologies)

### Germany's BSI

Germany's Federal Office for Information Security (Bundesamt für Sicherheit in der Informationstechnik) has attested to it. Carina Hilt, deputy press spokesperson at BSI, told [The Register](https://www.theregister.com/security/2026/07/04/confidential-computings-trust-mechanism-is-broken-the-fix-may-not-exist/5266056):

~~~
CC alone cannot satisfy the requirements for digital sovereignty.
~~~

~~~
dependencies on other services, such as identity and key
management etc., are also not mitigated by CC.
~~~

CC refers to Confidential Computing, and attested TLS is the core trust mechanism of CC.

# General Potential Objections

- [https://mailarchive.ietf.org/arch/msg/seat/k_uGnkjn8-eqZgNRHyhOdvTA-bg/](https://mailarchive.ietf.org/arch/msg/seat/k_uGnkjn8-eqZgNRHyhOdvTA-bg/)

# Reviews

## Conference Reviews
{{Intra-handshake.fail}} has been peer-reviewed and published at ESORICS 2026.

## IETF/IRTF
Several participants of the IETF/IRTF have attested to the results by independently reproducing the results and reviewing the code. Some of the participants have independently reproduced the results by developing their own formal models and a proof-of-concept implementation of the vulnerabilities. Some of the messages are mentioned below (**excluding** the messages of authors of {{Intra-handshake.fail}}):

- [https://mailarchive.ietf.org/arch/msg/seat/B7F1Dj_rjs8I0Kg3yCp3Rap0XeE/](https://mailarchive.ietf.org/arch/msg/seat/B7F1Dj_rjs8I0Kg3yCp3Rap0XeE/)
- [https://mailarchive.ietf.org/arch/msg/seat/aEV9dUFotAQzHndk23qBcwBT3as/](https://mailarchive.ietf.org/arch/msg/seat/aEV9dUFotAQzHndk23qBcwBT3as/)
- [https://mailarchive.ietf.org/arch/msg/seat/3Hv0E1sfXsvyBtl6AgY8j-SHHiw/](https://mailarchive.ietf.org/arch/msg/seat/3Hv0E1sfXsvyBtl6AgY8j-SHHiw/)
- [https://mailarchive.ietf.org/arch/msg/seat/5LJ6i9svomnhpyPHWPejM7fMmXQ/](https://mailarchive.ietf.org/arch/msg/seat/5LJ6i9svomnhpyPHWPejM7fMmXQ/)
- [https://mailarchive.ietf.org/arch/msg/seat/V_YqGUY3fEwaFwwyfA9DshpHet0/](https://mailarchive.ietf.org/arch/msg/seat/V_YqGUY3fEwaFwwyfA9DshpHet0/)
- [https://mailarchive.ietf.org/arch/msg/seat/JF_cwmHHEbrJ_W5V6yEetWWnii4/](https://mailarchive.ietf.org/arch/msg/seat/JF_cwmHHEbrJ_W5V6yEetWWnii4/)
- [https://mailarchive.ietf.org/arch/msg/seat/P_CYTycg0KG7cbKauFA-kVgX2jo/](https://mailarchive.ietf.org/arch/msg/seat/P_CYTycg0KG7cbKauFA-kVgX2jo/)
- [https://mailarchive.ietf.org/arch/msg/seat/ZJjJXpYwZ5nCVmz_W4FK6XiFEY4/](https://mailarchive.ietf.org/arch/msg/seat/ZJjJXpYwZ5nCVmz_W4FK6XiFEY4/)
- [https://mailarchive.ietf.org/arch/msg/seat/4so3LxHOOXHS1wnvhuoeWWgeCHk/](https://mailarchive.ietf.org/arch/msg/seat/4so3LxHOOXHS1wnvhuoeWWgeCHk/)
- [https://mailarchive.ietf.org/arch/msg/seat/Q6Jmc58v0c1lDV3ujIY0AX_ofGA/](https://mailarchive.ietf.org/arch/msg/seat/Q6Jmc58v0c1lDV3ujIY0AX_ofGA/)
- [https://mailarchive.ietf.org/arch/msg/seat/n4Me5QPCvwhxcEJndWePyishcoo/](https://mailarchive.ietf.org/arch/msg/seat/n4Me5QPCvwhxcEJndWePyishcoo/)
- [https://mailarchive.ietf.org/arch/msg/seat/beRzNNvwMifkRfJPfxecGoHpTDs/](https://mailarchive.ietf.org/arch/msg/seat/beRzNNvwMifkRfJPfxecGoHpTDs/)
- [https://mailarchive.ietf.org/arch/msg/cfrg/U5YHd91lYjiqCTt9BZyVDNFeUpM/](https://mailarchive.ietf.org/arch/msg/cfrg/U5YHd91lYjiqCTt9BZyVDNFeUpM/)
- [https://mailarchive.ietf.org/arch/msg/seat/aFCo4BMRDSUynvN9AQJatPjnXag/](https://mailarchive.ietf.org/arch/msg/seat/aFCo4BMRDSUynvN9AQJatPjnXag/)
- [https://mailarchive.ietf.org/arch/msg/seat/wb_Ys9MZd9u9oM2Bk-8tv7fvXGg/](https://mailarchive.ietf.org/arch/msg/seat/wb_Ys9MZd9u9oM2Bk-8tv7fvXGg/)
- [https://mailarchive.ietf.org/arch/msg/seat/ov8f-7cZKK5RZ-Mmjc6IhVSB-Fk/](https://mailarchive.ietf.org/arch/msg/seat/ov8f-7cZKK5RZ-Mmjc6IhVSB-Fk/)
- [https://mailarchive.ietf.org/arch/msg/seat/2uUuaD1DygjNDM4GT_-rYbwTiJk/](https://mailarchive.ietf.org/arch/msg/seat/2uUuaD1DygjNDM4GT_-rYbwTiJk/)
- [https://mailarchive.ietf.org/arch/msg/seat/pB39abN1QrH4_ATM_E78vxPTuxk/](https://mailarchive.ietf.org/arch/msg/seat/pB39abN1QrH4_ATM_E78vxPTuxk/)
- [https://mailarchive.ietf.org/arch/msg/seat/PxKCxMHe-SAiR9uhOOllrK4mUA4/](https://mailarchive.ietf.org/arch/msg/seat/PxKCxMHe-SAiR9uhOOllrK4mUA4/)
- [https://mailarchive.ietf.org/arch/msg/seat/T1xupUBwqYEBSHCTXgSHXZtdqz8/](https://mailarchive.ietf.org/arch/msg/seat/T1xupUBwqYEBSHCTXgSHXZtdqz8/)
- [https://mailarchive.ietf.org/arch/msg/seat/hRw46FwgmVdi9fqZm2fjKbln_IA/](https://mailarchive.ietf.org/arch/msg/seat/hRw46FwgmVdi9fqZm2fjKbln_IA/)
- [https://mailarchive.ietf.org/arch/msg/seat/UG7yE_klmRSxNy2HX6fzuFonDjM/](https://mailarchive.ietf.org/arch/msg/seat/UG7yE_klmRSxNy2HX6fzuFonDjM/)
- [https://mailarchive.ietf.org/arch/msg/seat/2hpeIldeFfE6o9q6L9Vkt00ACKA/](https://mailarchive.ietf.org/arch/msg/seat/2hpeIldeFfE6o9q6L9Vkt00ACKA/)
- [https://mailarchive.ietf.org/arch/msg/seat/gc2ij0vboehS_-v10-SNslxaZC0/](https://mailarchive.ietf.org/arch/msg/seat/gc2ij0vboehS_-v10-SNslxaZC0/)
- [https://mailarchive.ietf.org/arch/msg/seat/oO4mAfq5HJZptDDNrSnd7zDdX18/](https://mailarchive.ietf.org/arch/msg/seat/oO4mAfq5HJZptDDNrSnd7zDdX18/)
- [https://mailarchive.ietf.org/arch/msg/seat/XuJc_yEJPCMIuYcv2OM7XDogRCU/](https://mailarchive.ietf.org/arch/msg/seat/XuJc_yEJPCMIuYcv2OM7XDogRCU/)
- [https://mailarchive.ietf.org/arch/msg/seat/nVHlnbFIEh-cPQeMuDVOqx5YvWQ/](https://mailarchive.ietf.org/arch/msg/seat/nVHlnbFIEh-cPQeMuDVOqx5YvWQ/)
- [https://mailarchive.ietf.org/arch/msg/seat/xVU3C7qUOngcip7B4ZO5MJUT9Xg/](https://mailarchive.ietf.org/arch/msg/seat/xVU3C7qUOngcip7B4ZO5MJUT9Xg/)
- [https://mailarchive.ietf.org/arch/msg/seat/1gCcPw-7NopDRzzBzA3dFIgo3Rs/](https://mailarchive.ietf.org/arch/msg/seat/1gCcPw-7NopDRzzBzA3dFIgo3Rs/)
- [https://mailarchive.ietf.org/arch/msg/seat/t8aobzB374lWiLzrVrORY7kGYyQ/](https://mailarchive.ietf.org/arch/msg/seat/t8aobzB374lWiLzrVrORY7kGYyQ/)
- [https://mailarchive.ietf.org/arch/msg/seat/m3UyB6XLQzxaucejE_o8Pn41uSI/](https://mailarchive.ietf.org/arch/msg/seat/m3UyB6XLQzxaucejE_o8Pn41uSI/)
- [https://mailarchive.ietf.org/arch/msg/seat/gqHqcbbKva_oGE-jEDZu243gf-4/](https://mailarchive.ietf.org/arch/msg/seat/gqHqcbbKva_oGE-jEDZu243gf-4/)
- [https://mailarchive.ietf.org/arch/msg/seat/QD8QB1WVL-toNovGQ2Tk6DmmeEM/](https://mailarchive.ietf.org/arch/msg/seat/QD8QB1WVL-toNovGQ2Tk6DmmeEM/)
- [https://mailarchive.ietf.org/arch/msg/seat/vXN2pifZ5GXcC1xLwSfLCnUcFUE/](https://mailarchive.ietf.org/arch/msg/seat/vXN2pifZ5GXcC1xLwSfLCnUcFUE/)
- [https://mailarchive.ietf.org/arch/msg/seat/MGFXinb85XSaLkqjBEhmBZC7PcI/](https://mailarchive.ietf.org/arch/msg/seat/MGFXinb85XSaLkqjBEhmBZC7PcI/)
- [https://mailarchive.ietf.org/arch/msg/seat/js9VI4PB8yYmhg2ObaZB1a22fL4/](https://mailarchive.ietf.org/arch/msg/seat/js9VI4PB8yYmhg2ObaZB1a22fL4/)
- [https://mailarchive.ietf.org/arch/msg/seat/0RzORzX_VdlY5UQ_MWMmxZlnrjs/](https://mailarchive.ietf.org/arch/msg/seat/0RzORzX_VdlY5UQ_MWMmxZlnrjs/)
- [https://mailarchive.ietf.org/arch/msg/seat/W3MH1BDSUbm1WUPxGQihaIc1zTk/](https://mailarchive.ietf.org/arch/msg/seat/W3MH1BDSUbm1WUPxGQihaIc1zTk/)
- [https://mailarchive.ietf.org/arch/msg/seat/2_aGylmFHoLmqN7BBcYVoH-rNJk/](https://mailarchive.ietf.org/arch/msg/seat/2_aGylmFHoLmqN7BBcYVoH-rNJk/)
- [https://mailarchive.ietf.org/arch/msg/seat/7SYSuB83Kmr9qCb1V1F94n9W33U/](https://mailarchive.ietf.org/arch/msg/seat/7SYSuB83Kmr9qCb1V1F94n9W33U/)
- [https://mailarchive.ietf.org/arch/msg/seat/0SWfg2YNEAOtJQ7Zsf1xl4O-AOo/](https://mailarchive.ietf.org/arch/msg/seat/0SWfg2YNEAOtJQ7Zsf1xl4O-AOo/)
- [https://mailarchive.ietf.org/arch/msg/seat/1mfNw-bw8KsdJbl4saL99Fz4iec/](https://mailarchive.ietf.org/arch/msg/seat/1mfNw-bw8KsdJbl4saL99Fz4iec/)
- [https://mailarchive.ietf.org/arch/msg/seat/VyifG8zP5aworb_S1NR9FEUEXW0/](https://mailarchive.ietf.org/arch/msg/seat/VyifG8zP5aworb_S1NR9FEUEXW0/)
- [https://mailarchive.ietf.org/arch/msg/seat/CYwvM75z6rTId2A3ZZvZJmHxOig/](https://mailarchive.ietf.org/arch/msg/seat/CYwvM75z6rTId2A3ZZvZJmHxOig/)
- [https://mailarchive.ietf.org/arch/msg/ufmrg/29xFZX5C4oSGkpZAvXT_7YLW2Vc/](https://mailarchive.ietf.org/arch/msg/ufmrg/29xFZX5C4oSGkpZAvXT_7YLW2Vc/)
- [https://mailarchive.ietf.org/arch/msg/seat/u1HxYW9cJfVpi3Cf9q06ehwpYGE/](https://mailarchive.ietf.org/arch/msg/seat/u1HxYW9cJfVpi3Cf9q06ehwpYGE/)
- [https://mailarchive.ietf.org/arch/msg/seat/SG_A0016a-KMnXAkGtMUxokZmjc/](https://mailarchive.ietf.org/arch/msg/seat/SG_A0016a-KMnXAkGtMUxokZmjc/)
- [https://mailarchive.ietf.org/arch/msg/seat/3w7-OW2CAVr0-QBz97eAMxB_nMI/](https://mailarchive.ietf.org/arch/msg/seat/3w7-OW2CAVr0-QBz97eAMxB_nMI/)
- [https://mailarchive.ietf.org/arch/msg/seat/UnybcafvQ2D-IhUfTV228WQFNhA/](https://mailarchive.ietf.org/arch/msg/seat/UnybcafvQ2D-IhUfTV228WQFNhA/)
- [https://mailarchive.ietf.org/arch/msg/seat/rmVNeFbjax26l31n5pitHIxOQkk/](https://mailarchive.ietf.org/arch/msg/seat/rmVNeFbjax26l31n5pitHIxOQkk/)
- [https://mailarchive.ietf.org/arch/msg/seat/DghJdG3ysbPFKMQe8czz-tcIMq0/](https://mailarchive.ietf.org/arch/msg/seat/DghJdG3ysbPFKMQe8czz-tcIMq0/)
- [https://mailarchive.ietf.org/arch/msg/seat/rZLacid2wnEtaJwSbiIIft3T0FI/](https://mailarchive.ietf.org/arch/msg/seat/rZLacid2wnEtaJwSbiIIft3T0FI/)
- [https://mailarchive.ietf.org/arch/msg/seat/_kEBODNsTWjgadb5xnlj86dvhcs/](https://mailarchive.ietf.org/arch/msg/seat/_kEBODNsTWjgadb5xnlj86dvhcs/)
- [https://mailarchive.ietf.org/arch/msg/seat/qP3XC0MarFFA3SMbBpWWJtxACNA/](https://mailarchive.ietf.org/arch/msg/seat/qP3XC0MarFFA3SMbBpWWJtxACNA/)
- [https://mailarchive.ietf.org/arch/msg/seat/kkjQhi4yvJ_iAwYrPw1crFh-m-0/](https://mailarchive.ietf.org/arch/msg/seat/kkjQhi4yvJ_iAwYrPw1crFh-m-0/)
- [https://mailarchive.ietf.org/arch/msg/seat/vBkdKtKzTt4F91VprfKIndgmT2o/](https://mailarchive.ietf.org/arch/msg/seat/vBkdKtKzTt4F91VprfKIndgmT2o/)
- [https://mailarchive.ietf.org/arch/msg/seat/Huu_AFu11BTrdxK3I8hmw2jjp8Q/](https://mailarchive.ietf.org/arch/msg/seat/Huu_AFu11BTrdxK3I8hmw2jjp8Q/)
- [https://mailarchive.ietf.org/arch/msg/seat/oOnioxkB__QZIvhFn5naW6jIXzg/](https://mailarchive.ietf.org/arch/msg/seat/oOnioxkB__QZIvhFn5naW6jIXzg/)
- [https://mailarchive.ietf.org/arch/msg/seat/iWsCCAl8YZ-pOTA7siNUGsfliHQ/](https://mailarchive.ietf.org/arch/msg/seat/iWsCCAl8YZ-pOTA7siNUGsfliHQ/)
- [https://mailarchive.ietf.org/arch/msg/seat/-HGPUR5CvuVWcOAg37cSxwoATm0/](https://mailarchive.ietf.org/arch/msg/seat/-HGPUR5CvuVWcOAg37cSxwoATm0/)
- [https://mailarchive.ietf.org/arch/msg/seat/LnLYE7bGQOmCxVXq6stiOtKwc1s/](https://mailarchive.ietf.org/arch/msg/seat/LnLYE7bGQOmCxVXq6stiOtKwc1s/)
- [https://mailarchive.ietf.org/arch/msg/seat/o_bIJhOdB4j1g0nczxPZwFXtCo8/](https://mailarchive.ietf.org/arch/msg/seat/o_bIJhOdB4j1g0nczxPZwFXtCo8/)
- [https://mailarchive.ietf.org/arch/msg/seat/hy4qVQJQGR82-bskQ_UGI6iel1Y/](https://mailarchive.ietf.org/arch/msg/seat/hy4qVQJQGR82-bskQ_UGI6iel1Y/)
- [https://mailarchive.ietf.org/arch/msg/seat/3J3s_YFnf9IQ87Tv2c1q4f36xKQ/](https://mailarchive.ietf.org/arch/msg/seat/3J3s_YFnf9IQ87Tv2c1q4f36xKQ/)
- [https://mailarchive.ietf.org/arch/msg/seat/JWKMYY1YG1E2iS_HyQ4rDmOsDGw/](https://mailarchive.ietf.org/arch/msg/seat/JWKMYY1YG1E2iS_HyQ4rDmOsDGw/)
- [https://mailarchive.ietf.org/arch/msg/seat/rK1nDSewAbVL_weOp98knYZcg6s/](https://mailarchive.ietf.org/arch/msg/seat/rK1nDSewAbVL_weOp98knYZcg6s/)
- [https://mailarchive.ietf.org/arch/msg/seat/Wjuz0fIj8tjYocUmiZZXcSwwFHw/](https://mailarchive.ietf.org/arch/msg/seat/Wjuz0fIj8tjYocUmiZZXcSwwFHw/)
- [https://mailarchive.ietf.org/arch/msg/seat/SYiV4KZNr20re6QkGmyWS3pPteA/](https://mailarchive.ietf.org/arch/msg/seat/SYiV4KZNr20re6QkGmyWS3pPteA/)
- [https://mailarchive.ietf.org/arch/msg/seat/ZYgxm1ibt6p4dL7xF1YNdl0XSpc/](https://mailarchive.ietf.org/arch/msg/seat/ZYgxm1ibt6p4dL7xF1YNdl0XSpc/)
- [https://mailarchive.ietf.org/arch/msg/seat/6LKgOp22YRxGTYb-i-BxiMGzMW4/](https://mailarchive.ietf.org/arch/msg/seat/6LKgOp22YRxGTYb-i-BxiMGzMW4/)
- [https://mailarchive.ietf.org/arch/msg/seat/3oHcKPtXLfBUYCZoN1nnO6e1F-s/](https://mailarchive.ietf.org/arch/msg/seat/3oHcKPtXLfBUYCZoN1nnO6e1F-s/)
- [https://mailarchive.ietf.org/arch/msg/seat/aSybH9ihnNjN7SjdhhY_XtxhMtc/](https://mailarchive.ietf.org/arch/msg/seat/aSybH9ihnNjN7SjdhhY_XtxhMtc/)
- [https://mailarchive.ietf.org/arch/msg/seat/d_G8r7LMGjA45BPexZwsfmmAtJY/](https://mailarchive.ietf.org/arch/msg/seat/d_G8r7LMGjA45BPexZwsfmmAtJY/)
- [https://mailarchive.ietf.org/arch/msg/seat/u-za86_YJ0spwBXBwTVQzwiOCrU/](https://mailarchive.ietf.org/arch/msg/seat/u-za86_YJ0spwBXBwTVQzwiOCrU/)
- [https://mailarchive.ietf.org/arch/msg/seat/P4IMdvCx8lSEKrCiJIjbpBCRr4g/](https://mailarchive.ietf.org/arch/msg/seat/P4IMdvCx8lSEKrCiJIjbpBCRr4g/)
- [https://mailarchive.ietf.org/arch/msg/seat/-AO9yFJoflV1wDwwch45dmqkmyo/](https://mailarchive.ietf.org/arch/msg/seat/-AO9yFJoflV1wDwwch45dmqkmyo/)
- [https://mailarchive.ietf.org/arch/msg/seat/H0LqHfBasQml69Y-9Zl_njfsE8s/](https://mailarchive.ietf.org/arch/msg/seat/H0LqHfBasQml69Y-9Zl_njfsE8s/)
- [https://mailarchive.ietf.org/arch/msg/seat/3hOGlYyc_yntmvT0tjYxldlwaxM/](https://mailarchive.ietf.org/arch/msg/seat/3hOGlYyc_yntmvT0tjYxldlwaxM/)
- [https://mailarchive.ietf.org/arch/msg/seat/JbwL9cdl6fiP0vBGgASUUDmaPy8/](https://mailarchive.ietf.org/arch/msg/seat/JbwL9cdl6fiP0vBGgASUUDmaPy8/)
- [https://mailarchive.ietf.org/arch/msg/seat/TtewHbMGKBQOKD2sqrgTrnpCOkI/](https://mailarchive.ietf.org/arch/msg/seat/TtewHbMGKBQOKD2sqrgTrnpCOkI/)
- [https://mailarchive.ietf.org/arch/msg/seat/UsIj6o7wf4hX_uCL51TCTv-wFxU/](https://mailarchive.ietf.org/arch/msg/seat/UsIj6o7wf4hX_uCL51TCTv-wFxU/)
- [https://mailarchive.ietf.org/arch/msg/seat/a6c8D6PBDRe0x4DAqXM3t4EPc4c/](https://mailarchive.ietf.org/arch/msg/seat/a6c8D6PBDRe0x4DAqXM3t4EPc4c/)
- [https://mailarchive.ietf.org/arch/msg/seat/prB537Jht2kELVCSrTRktjbp7Y4/](https://mailarchive.ietf.org/arch/msg/seat/prB537Jht2kELVCSrTRktjbp7Y4/)
- [https://mailarchive.ietf.org/arch/msg/seat/RPnKYfUCD_MRw3hnA00zg684yGM/](https://mailarchive.ietf.org/arch/msg/seat/RPnKYfUCD_MRw3hnA00zg684yGM/)
- [https://mailarchive.ietf.org/arch/msg/seat/nMH_0sLLU5MekoEnzWKJnIJmaSk/](https://mailarchive.ietf.org/arch/msg/seat/nMH_0sLLU5MekoEnzWKJnIJmaSk/)
- [https://mailarchive.ietf.org/arch/msg/seat/GJCA31mgAehlgFPRu_yHA10lKPI/](https://mailarchive.ietf.org/arch/msg/seat/GJCA31mgAehlgFPRu_yHA10lKPI/)
- [https://mailarchive.ietf.org/arch/msg/seat/9f-21JMK6s1Pdcob6mPo06rNwmQ/](https://mailarchive.ietf.org/arch/msg/seat/9f-21JMK6s1Pdcob6mPo06rNwmQ/)
- [https://mailarchive.ietf.org/arch/msg/seat/8qq_GFT391IEbGZZQUtYMONX9U0/](https://mailarchive.ietf.org/arch/msg/seat/8qq_GFT391IEbGZZQUtYMONX9U0/)
- [https://mailarchive.ietf.org/arch/msg/seat/xzu2UlClYMkG8gNSOClxGJgwnOI/](https://mailarchive.ietf.org/arch/msg/seat/xzu2UlClYMkG8gNSOClxGJgwnOI/)
- Exploit: [https://mailarchive.ietf.org/arch/msg/seat/MfxWpRtlTqPElX8vX4v8uiN65TU/](https://mailarchive.ietf.org/arch/msg/seat/MfxWpRtlTqPElX8vX4v8uiN65TU/)
- [https://mailarchive.ietf.org/arch/msg/seat/PkU0jW_xHAF18rZmtZJ2A2p_wHs/](https://mailarchive.ietf.org/arch/msg/seat/PkU0jW_xHAF18rZmtZJ2A2p_wHs/)
- [https://mailarchive.ietf.org/arch/msg/seat/jZmdYKQlfherbhowIEmZRw2HF1c/](https://mailarchive.ietf.org/arch/msg/seat/jZmdYKQlfherbhowIEmZRw2HF1c/)
- [https://mailarchive.ietf.org/arch/msg/seat/-0j6UpsD_CebqPPMNkDJCjySqEI/](https://mailarchive.ietf.org/arch/msg/seat/-0j6UpsD_CebqPPMNkDJCjySqEI/)
- [https://mailarchive.ietf.org/arch/msg/rats/ssDrZRFW4s6CSaYeA9ImH0PPQ10/](https://mailarchive.ietf.org/arch/msg/rats/ssDrZRFW4s6CSaYeA9ImH0PPQ10/)
- [https://mailarchive.ietf.org/arch/msg/rats/OPBI_Wd-RoTzzdh5D0JZoWlNGI8/](https://mailarchive.ietf.org/arch/msg/rats/OPBI_Wd-RoTzzdh5D0JZoWlNGI8/)
- [https://mailarchive.ietf.org/arch/msg/rats/nfrdr1T9Pdp6D_kj2Et3XZk-hOY/](https://mailarchive.ietf.org/arch/msg/rats/nfrdr1T9Pdp6D_kj2Et3XZk-hOY/)
- [https://mailarchive.ietf.org/arch/msg/rats/gMMvtP1IXsXFfb0X5nMhRTaLLok/](https://mailarchive.ietf.org/arch/msg/rats/gMMvtP1IXsXFfb0X5nMhRTaLLok/)
- [https://mailarchive.ietf.org/arch/msg/rats/yaGG4sVf4pCfJ0HNPPRv3Xg0cG8/](https://mailarchive.ietf.org/arch/msg/rats/yaGG4sVf4pCfJ0HNPPRv3Xg0cG8/)
- [https://mailarchive.ietf.org/arch/msg/rats/DaA1jDQNF-bdO5x-dkVbSzlHcD4/](https://mailarchive.ietf.org/arch/msg/rats/DaA1jDQNF-bdO5x-dkVbSzlHcD4/)
- [https://mailarchive.ietf.org/arch/msg/rats/ptkHZUDzSoYnD6R5zln6HcE1cv4/](https://mailarchive.ietf.org/arch/msg/rats/ptkHZUDzSoYnD6R5zln6HcE1cv4/)
- [https://mailarchive.ietf.org/arch/msg/seat/n1-mBLW1m4TKiGsQqOhOIkbNxVs/](https://mailarchive.ietf.org/arch/msg/seat/n1-mBLW1m4TKiGsQqOhOIkbNxVs/)
- [https://mailarchive.ietf.org/arch/msg/seat/mBHcB8YRR0HVcyihhjm11XqRhWE/](https://mailarchive.ietf.org/arch/msg/seat/mBHcB8YRR0HVcyihhjm11XqRhWE/)
- [https://mailarchive.ietf.org/arch/msg/seat/zY3vdP_TZKZIdK_kpcrwWQuYf8s/](https://mailarchive.ietf.org/arch/msg/seat/zY3vdP_TZKZIdK_kpcrwWQuYf8s/)
- [https://mailarchive.ietf.org/arch/msg/seat/QcXGunfoT1OKrBI_FRsgpNsXvn4/](https://mailarchive.ietf.org/arch/msg/seat/QcXGunfoT1OKrBI_FRsgpNsXvn4/)
- [https://mailarchive.ietf.org/arch/msg/seat/FSh0tTa7h1NcaeVZENqz6wg45C8/](https://mailarchive.ietf.org/arch/msg/seat/FSh0tTa7h1NcaeVZENqz6wg45C8/)
- [https://mailarchive.ietf.org/arch/msg/seat/5uos1xo5lkLisK-9RGJWLJaAnmk/](https://mailarchive.ietf.org/arch/msg/seat/5uos1xo5lkLisK-9RGJWLJaAnmk/)
- [https://mailarchive.ietf.org/arch/msg/seat/2Vyb3hcqRoJF4tLkJOxs2CueNuw/](https://mailarchive.ietf.org/arch/msg/seat/2Vyb3hcqRoJF4tLkJOxs2CueNuw/)
- [https://mailarchive.ietf.org/arch/msg/seat/9mDNq-Fv3-9726qe_te0nfYKMaM/](https://mailarchive.ietf.org/arch/msg/seat/9mDNq-Fv3-9726qe_te0nfYKMaM/)
- [https://mailarchive.ietf.org/arch/msg/seat/KwtGScLIYvUCW2A0HxAS5s9XMMo/](https://mailarchive.ietf.org/arch/msg/seat/KwtGScLIYvUCW2A0HxAS5s9XMMo/)
- [https://mailarchive.ietf.org/arch/msg/seat/SpLBEi5_nMr51gSng5oqS1uTlxU/](https://mailarchive.ietf.org/arch/msg/seat/SpLBEi5_nMr51gSng5oqS1uTlxU/)
- [https://mailarchive.ietf.org/arch/msg/seat/b2laJbuyFQQr6Q1nUCbpKa_PNz8/](https://mailarchive.ietf.org/arch/msg/seat/b2laJbuyFQQr6Q1nUCbpKa_PNz8/)
- [https://mailarchive.ietf.org/arch/msg/seat/V-3QA8_dX1A5mdKxoVy-1z_8RlA/](https://mailarchive.ietf.org/arch/msg/seat/V-3QA8_dX1A5mdKxoVy-1z_8RlA/)
- [https://mailarchive.ietf.org/arch/msg/seat/vjIo3JCMjHglRNaSSHNOqjKgDxs/](https://mailarchive.ietf.org/arch/msg/seat/vjIo3JCMjHglRNaSSHNOqjKgDxs/)
- [https://mailarchive.ietf.org/arch/msg/seat/pE1j3aP-qvaUgT-Q88JextCIlcc/](https://mailarchive.ietf.org/arch/msg/seat/pE1j3aP-qvaUgT-Q88JextCIlcc/)
- [https://mailarchive.ietf.org/arch/msg/seat/uojEp8S21Ftf2osLCJNoR8xPzKA/](https://mailarchive.ietf.org/arch/msg/seat/uojEp8S21Ftf2osLCJNoR8xPzKA/)
- [https://mailarchive.ietf.org/arch/msg/seat/xP6PxDJhAH9bnefUjlKc0f96ak8/](https://mailarchive.ietf.org/arch/msg/seat/xP6PxDJhAH9bnefUjlKc0f96ak8/)
- [https://mailarchive.ietf.org/arch/msg/seat/krTrXMiNIPyYzVDvlXlJB0UvaSk/](https://mailarchive.ietf.org/arch/msg/seat/krTrXMiNIPyYzVDvlXlJB0UvaSk/)
- [https://mailarchive.ietf.org/arch/msg/seat/5dHBv3DyUy4Fprh71i90x6pHPCY/](https://mailarchive.ietf.org/arch/msg/seat/5dHBv3DyUy4Fprh71i90x6pHPCY/)
- [https://mailarchive.ietf.org/arch/msg/rats/HErXLOWPTDmOK6RMVO8J0lEGCyU/](https://mailarchive.ietf.org/arch/msg/rats/HErXLOWPTDmOK6RMVO8J0lEGCyU/)
- [https://mailarchive.ietf.org/arch/msg/rats/QqstD1bsKrZrfQ_VQU-Z9KhYnxM/](https://mailarchive.ietf.org/arch/msg/rats/QqstD1bsKrZrfQ_VQU-Z9KhYnxM/)
- [https://mailarchive.ietf.org/arch/msg/rats/Oh4lBsX5wtnqPJM1cPOkt1mPOAQ/](https://mailarchive.ietf.org/arch/msg/rats/Oh4lBsX5wtnqPJM1cPOkt1mPOAQ/)
- [https://mailarchive.ietf.org/arch/msg/rats/dMAZ-uAbZIlUxiDbO_0ZBVh4q90/](https://mailarchive.ietf.org/arch/msg/rats/dMAZ-uAbZIlUxiDbO_0ZBVh4q90/)
- [https://mailarchive.ietf.org/arch/msg/rats/FRdzVOJ5OBs4M1yuFk_ntxYl1yI/](https://mailarchive.ietf.org/arch/msg/rats/FRdzVOJ5OBs4M1yuFk_ntxYl1yI/)
- [https://mailarchive.ietf.org/arch/msg/rats/qr4w7FinCkG1qt27aCCjJKruP5E/](https://mailarchive.ietf.org/arch/msg/rats/qr4w7FinCkG1qt27aCCjJKruP5E/)
- [https://mailarchive.ietf.org/arch/msg/ufmrg/mf_CtbtSDHPz3uMHRXele2vwYr8/](https://mailarchive.ietf.org/arch/msg/ufmrg/mf_CtbtSDHPz3uMHRXele2vwYr8/)

### Main Questions

In short, five main questions have been raised by WG participants in support of our work:

- What **security property** hybrid (intra- + post-handshake attestation) provides that post-handshake attestation alone cannot provide?
- Since continuous attestation is required in most use cases {{CSA-eBPF}} {{MITRE-Continuous-Attestation}}, how is **additional complexity** of **intra**-handshake attestation justified? Use cases with one-time attestation can be covered by doing attestation round immediately after Connection Establishment Time: see [reference](https://www.ietf.org/archive/id/draft-usama-seat-intra-vs-post-04.html#section-6-2).
- What is the benefit of doing **signatures** of remote attestation **within** the handshake (as this latency can be exploited)? We add that **verification** of signatures within the handshake is also time consuming, which can be exploited too. See [reference](https://www.ietf.org/archive/id/draft-usama-seat-intra-vs-post-04.html#section-4.2.4).
- How evidence is bound to the secure channel without involving any **shared secret**? See {{TLS-RA}}.
- How does a verifying relying party get the legitimate PIIDs and CHIP_IDs?

### Guidance Text

- Evidence MUST be bound to the secure channel. Failure to do so results in
relay attacks {{CVE-2026-33697}}, {{EUVD-2026-16488}}, {{GHSA-Cocos-AI}}.
- Verifier MUST have access to legitimate hardware identifiers of the
Attester. Failure to do so results in relay attacks {{GHSA-Edgeless-Systems}}.
- Verifier MUST carefully check the binding. Failure to do so results in
relay attacks {{GHSA-Cocos-AI2}}, {{GHSA-Cocos-AI3}}.
- Binder MUST contain shared secrets. Failure to do so results in relay
attacks {{GHSA-Privasys-rustls}}, {{GHSA-Privasys-go}}, {{GHSA-Privasys-eov}}, {{GHSA-Privasys-eom}}, {{GHSA-Privasys-rtc}}, {{GHSA-Privasys-rtc-da}}, {{GHSA-Privasys-rtc-tcu}}.

# Security Considerations

All of this document is about the **insecurity** of **intra**-handshake (aka early) attestation.

By no means should the vendors mentioned in this draft be considered less secure than any other vendors implementing intra-handshake attestation solutions. In particular, those who have closed-source implementations are most likely more vulnerable than the open-source ones, since the former cannot easily be reviewed by the security community. Even extensive security reviews of closed-source implementations by cybersecurity firms often do not perform formal analysis, and thus such reviews may miss corner cases and subtle vulnerabilities.

# Ethical Considerations

Eva C. M. Willems contributed the discussion of AI-agent governability, distinguishing technical attestation from the broader conditions for effective governance.

We (i.e., the super set of all authors involved in this research, including but not limited to Muhammad Usama Sardar, Mariam Moustafa, Tuomas Aura, Viacheslav Dubeyko, Jean-Marie Jacquet, Songbo Bu, Chengxin Huang, Haowen Song, Kaya Ercihan, Dr. Kubilay Ahmet Küçük, Blake Morrison, Sylvain Bellemare, Eva C. M. Willems, Justin DESSENNES SAINTEN, Massimiliano Brighindi, Mikerah Quintyne-Collins, Iman Schrock, Islam Aboubakarov, Ammara Gul, and Venkat Malladi) are ethical researchers aiming to protect the community from the potential harm caused by the exploitability of the vulnerabilities in early attestation ecosystem.
The finders of {{sec-credits}} have **responsibly disclosed** the vulnerabilities to the respective developers and maintainers following their respective disclosure processes and provided them our proposed mitigations and requested them to take rapid action.

We have released only the formal analysis for {{CVE-2026-33697}}. To minimize exploit in the wild, we have not publicly released the proof-of-concept exploit code.

We have not retrieved any real data or key from any real system. We have not released any key to any public forum or to any person.


## Evidence of Explanation of Vulnerabilities to the Authors of Vulnerable Drafts
To the best of our abilities, knowledge, and understanding, we have tried to explain the vulnerabilities to the authors of vulnerable drafts {{I-D.fossati-tls-attestation-09}}, {{I-D.fossati-seat-early-attestation}}, and {{I-D.ritz-seat-facts}} first privately in several meetings and then later on publicly for at least half a year at several forums, including but not limited to CCC Attestation SIG and IETF/IRTF. Please see the (non-exhaustive list of) recordings {{sec-recordings}} and the archives {{sec-archives}} below. We sincerely thank the authors of {{I-D.fossati-tls-attestation-10}} for withdrawing their draft to protect further exploits mentioned in {{sec-news}}.
We also sincerely thank the author of {{I-D.ritz-seat-facts}} for archiving the draft.

### Recordings
{: #sec-recordings }

| Event/Host | Venue | Date(s) | Evidence |
| --- | --- | --- | --- |
| UFMRG @ [IETF 127](https://www.ietf.org/meeting/127/) | San Francisco, USA (Virtual) | 20 November, 2026  | [slides](https://datatracker.ietf.org/meeting/127/materials/slides-127-ufmrg-earlyattestationbleed-and-earlyattestationtschuss-00), [video](https://youtu.be/0IGyCGou1tk?t=5150) |
| DINRG @ [IETF 127](https://www.ietf.org/meeting/127/) | San Francisco, USA (Virtual) | 16 November, 2026  | [slides](https://datatracker.ietf.org/meeting/127/materials/slides-127-dinrg-earlyattestationbleed-and-earlyattestationtschuss-00), [video](https://youtu.be/MnrA2-3davw?t=5915) |
| [Data Security Work Stream (DSWS)](https://www.ga4gh.org/work_stream/data-security/) at the [Global Alliance for Genomics and Health (GA4GH)](https://www.ga4gh.org/) | Virtual | 16 Nov, 2026 | [slides](https://www.researchgate.net/publication/418309490_Presentation_EarlyAttestationTschuss_EAT), [video](https://us02web.zoom.us/rec/share/r5JFsGLI39okHloPsl18Mdqgi_d66g4nX0VjhN_YfxvFn7ZQ4t3qmpadyTbwAZZD.YDwncy74MPzJlsOR) |
| HotRFC @ [IETF 127](https://www.ietf.org/meeting/127/) | San Francisco, USA (Virtual) | 15 November, 2026  | [slides](https://datatracker.ietf.org/meeting/127/materials/slides-127-hotrfc-sessa-confidential-computing-and-digital-sovereignty-00), [video](https://youtu.be/_c7VYycfRXA?t=3962) |
| [IETF 127 Hackathon](https://www.ietf.org/meeting/hackathons/127-hackathon/) | San Francisco, USA (Virtual) | 15 November, 2026  | [Hackathon project](https://wiki.ietf.org/en/meeting/127/hackathon#earlyattestationbleed-earlyattestationtsch%C3%BCss-eat-and-co-cve-2026-100835-of-cvss-91-and-41-other-cves-of-up-to-expected-cvss-100-on-early-attestation), [slides](https://datatracker.ietf.org/meeting/127/materials/slides-127-hackathon-sessd-earlyattestationbleed-and-earlyattestationtschuss-01), [video](https://youtu.be/d44apZBtXwI?t=1027) |
| [BioHackathon Europe](https://biohackathon-europe.org/) | Barcelona, Spain (Virtual) | 9-13 Nov, 2026 | [Proposal](https://github.com/elixir-europe/biohackathon-projects-2026/blob/main/27.md) |
| [Security WG](https://ripe93.ripe.net/programme/meeting-plan/sessions/137/) @ [RIPE 93](https://ripe93.ripe.net/) | Sofia, Bulgaria (Virtual) | 27 Oct, 2026 | [abstract](https://ripe93.ripe.net/programme/meeting-plan/sessions/137/GJXMGP/), [slides](https://pretalx.ripe.net/media/ripe-93/submissions/GJXMGP/resources/20261027_RIPE_93_Sec_e4tTL66.pdf), [transcript](https://ripe93.ripe.net/programme/meeting-plan/sessions/137/transcript/), [video](https://ripe93.ripe.net/programme/meeting-plan/sessions/137/GJXMGP/#video) |
| System Boot and Security MC @ [Linux Plumbers Conference 2026](https://lpc.events/event/20/) | Prague, Czechia | 5 Oct, 2026 | [abstract](https://lpc.events/event/20/contributions/2585/), [slides](https://lpc.events/event/20/contributions/2585/attachments/2040/4688/20261005_LPC_2026_Security.pdf), [video](https://www.youtube.com/watch?v=KL6EX8hcFKc) |
| BoF @ [Linux Plumbers Conference 2026](https://lpc.events/event/20/) | Prague, Czechia | 5 Oct, 2026 | [abstract](https://lpc.events/event/20/contributions/2640/), [slides](https://lpc.events/event/20/contributions/2640/attachments/2049/4690/20261005_LPC_2026_BoF.pdf), video |
| [GA4GH 14th Plenary Meeting](https://www.ga4gh.org/event/14th-plenary/) | Singapore | 28 Sept-2 Oct, 2026 | [slides](https://www.researchgate.net/publication/415074362_Presentation_Safeguarding_GA4GH_Ecosystem_from_High-and_Critical-Severity_Vulnerabilities_in_Former_GIF_Design_for_Attested_TLS_draft-fossati-seat-early-attestation), [report](https://www.ga4gh.org/wp-content/uploads/2026/11/GA4GH-14th-Plenary-Meeting-Report.pdf), [video](https://youtu.be/Rm4SttVkJWM?t=3153) |
| [PET-CON 2026.2: 16th Privacy Enhancing Techniques Convention](https://fg-pet.gi.de/veranstaltung/16th-privacy-enhancing-techniques-convention) | Lübeck, Germany | 28-29 Sept, 2026 | [slides](https://www.researchgate.net/publication/414897198_Presentation_EarlyAttestationBleed_Three_Critical-severity_Vulnerabilities_of_CVSS_90_in_Confidential_Computing) |
| [ESORICS 2026](https://sites.google.com/di.uniroma1.it/esorics2026/) | Rome, Italy | 14-18 Sept, 2026 | [slides](https://www.researchgate.net/publication/414416257_Intra-handshakefail_CVE-2026-33697_High-severity_CVE_in_Attested_TLS) |
| [IETF RATS Interim meeting](https://datatracker.ietf.org/meeting/interim-2026-rats-03/session/rats) | Virtual | 14 Sept, 2026 | [slides](https://datatracker.ietf.org/meeting/interim-2026-rats-03/materials/slides-interim-2026-rats-03-sessa-protecting-the-rats-ecosystem-from-critical-severity-vulnerabilities-00), [video](https://youtu.be/y5_SR0-DzH0?t=255) |
| Hackathon @ [RIOT Summit 2026](https://summit.riot-os.org/2026/) | Grenoble, France | 4 September, 2026 | [topic synopsis](https://notes.inria.fr/2ppogr2fTSKusRog3RXbPQ?view#topic-security-analysis-of-attested-tls-and-attested-edhoc) |
| [RIOT Summit 2026](https://summit.riot-os.org/2026/) | Grenoble, France | 2-4 September, 2026 | [abstract](https://summit.riot-os.org/2026/blog/speakers/muhammad-usama-sardar/), [slides](https://www.researchgate.net/publication/413988306_Security_Analysis_of_Attested_TLS_and_Attested_EDHOC), video |
| [Data Security Work Stream (DSWS)](https://www.ga4gh.org/work_stream/data-security/) at the [Global Alliance for Genomics and Health (GA4GH)](https://www.ga4gh.org/) | Virtual | 24 Aug, 2026 | [slides](https://www.researchgate.net/publication/413569575_High-Severity_Vulnerabilities_in_Former_GIF_Design_for_Attested_TLS_draft-fossati-seat-early-attestation), [video](https://us02web.zoom.us/rec/share/UAn381deia-aMNmjGHhMqxocc1HcyF7ksLlaeeKefxO4bSC2mHPzwPQPYGe2dnZR.zfleYCmmtiteo_NS) |
| Confidential AI Public Side Meeting @ [IETF 126](https://www.ietf.org/meeting/126/) | Vienna, Austria | 21 July, 2026 | [plan](https://mailarchive.ietf.org/arch/msg/126attendees/odgd_xmhjQXiR_aLYdqtVvDJeF4/), [slides](https://www.researchgate.net/publication/410954219_Proposed_RG_Confidential_Computing_for_Agentic_AI) |
| SEAT @ [IETF 126](https://www.ietf.org/meeting/126/) | Vienna, Austria | 21 July, 2026 | [slides](https://datatracker.ietf.org/meeting/126/materials/slides-126-seat-binding-properties-of-expat-00.pdf), [video](https://youtu.be/Fb5Hzh1mp1E?t=4189) |
| [IETF 126 Hackdemo Happy Hour](https://wiki.ietf.org/en/meeting/126/hackathon/hackdemo) | Vienna, Austria | 20 July, 2026  | [Hackathon project](https://wiki.ietf.org/en/meeting/126/hackathon#cve-2026-33697-cvss-75-intra-handshakefail), [demo](https://wiki.ietf.org/en/meeting/126/hackathon/hackdemo) |
| Confidential Computing Public Side Meeting @ [IETF 126](https://www.ietf.org/meeting/126/) | Vienna, Austria | 20 July, 2026  | [plan](https://mailarchive.ietf.org/arch/msg/126attendees/V9BKZJ_DGkZPdlnjBaUeyluhbqQ/), [slides](https://www.researchgate.net/publication/410954219_Proposed_RG_Confidential_Computing_for_Agentic_AI) |
| HotRFC @ [IETF 126](https://www.ietf.org/meeting/126/) | Vienna, Austria | 19 July, 2026  | [slides](https://datatracker.ietf.org/meeting/126/materials/slides-126-hotrfc-sessa-15-confidential-computing-and-digital-sovereignty-00), [video](https://youtu.be/FDHWRijxKso?t=3285) |
| [IETF 126 Hackathon](https://www.ietf.org/meeting/hackathons/126-hackathon/) | Vienna, Austria | 19 July, 2026  | [Hackathon project](https://wiki.ietf.org/en/meeting/126/hackathon#cve-2026-33697-cvss-75-intra-handshakefail), [slides](https://datatracker.ietf.org/meeting/126/materials/slides-126-hackathon-sessd-intra-handshakefail-cve-2026-33697-00), [video](https://youtu.be/GRqyrDIEgEw?t=1340) |
| IEPG @ [IETF 126](https://www.ietf.org/meeting/126/) | Vienna, Austria | 19 July, 2026  | [slides](https://datatracker.ietf.org/meeting/126/materials/slides-126-iepg-sessa-05-intra-handshakefail-cve-2026-33697-00), [video](https://youtu.be/g8q_u19vXzk?t=4404) |
| [Workshop](https://www.wissenschaftsnacht-dresden.de/programm/detailansicht/confidential-computing-15585) @ [Dresden Science Night 2026](https://www.wissenschaftsnacht-dresden.de/en/) | Dresden | 26 June, 2026  | [demo](https://www.wissenschaftsnacht-dresden.de/programm/detailansicht/confidential-computing-15585) |
| [Output 2026](https://output-dd.de/) | Dresden | 25 June, 2026 | [demo](https://output-dd.de/projekte/relay-attacks-in-intra-handshake-attestation-for-confidential-agentic-ai-systems/) |
| [Confidential Computing Summit 2026](https://events.linuxfoundation.org/confidential-computing-summit/) (presented by Jens Albers) | San Francisco, USA | 23-24 June, 2026 | [poster](https://www.researchgate.net/publication/411851358_Standardization_of_Attested_TLS) |
| [Confidential Containers Community Meeting](https://confidentialcontainers.org/) @ [Cloud Native Computing Foundation](https://www.cncf.io/) | Virtual | 30 April, 2026  | [slides](https://www.researchgate.net/publication/411849492_Relay_Attacks_in_Intra-handshake_Attestation), [video](https://zoom.us/rec/share/3thZhsRi-BZJL-GqjnwGzh7inbltuKIlpVjqMlWp6WRdMTZ66Z8p-8YjaaeOfbhX.CoH6YBukaKua0gkt) around timestamp 00:27:00 |
| GIF Project showcase @ [GA4GH April Connect 2026](https://www.ga4gh.org/event/april-connect-2026/) | Montreal, Canada (virtual) | 17 April, 2026 | [slides](https://www.researchgate.net/publication/412136610_Trusted_Research_Environment_TRE_Open_Suite), [video](https://youtu.be/Kr9oxp1fdn0?t=1083), [report](https://www.ga4gh.org/document/arpril-connect-2026-meeting-report/) |
| [NSA Symposium on Hot Topics in the Science of Security (HotSoS) 2026](https://sos-vo.org/group/hotsos/) | Virtual | 16 April, 2026 | [abstract](https://sos-vo.org/group/hotsos/2026/sardar), [slides](https://sos-vo.org/system/files/2026-04/20260416_HotSoS%20%281%29.pdf), [video](https://sos-vo.org/group/hotsos/2026/sardar) |
| [PET-CON 2026.1: 15th Privacy Enhancing Techniques Convention](https://fg-pet.gi.de/veranstaltung/15th-privacy-enhancing-techniques-convention) | Karlsruhe, Germany | 16-17 April, 2026 | [slides](https://www.researchgate.net/publication/411849502_Formal_Analysis_of_Attested_TLS), [poster](https://www.researchgate.net/publication/411852738_Formal_Analysis_of_Attested_TLS_and_Standardization_in_the_IETF) |
| [GTMFS 2026: Annual Meeting of the WG "Formal Methods in Security"](https://gtmfs2026.sciencesconf.org/program?lang=en) | Luz-Saint-Sauveur, France | 24-26 Mar, 2026  | [slides](https://www.researchgate.net/publication/411853715_Relay_Attacks_in_Intra-handshake_Attestation) |
| CFRG @ [IETF 125](https://www.ietf.org/meeting/125/) | Shenzhen, China (virtual) | 19 Mar, 2026  | [slides](https://datatracker.ietf.org/meeting/125/materials/slides-125-cfrg-relay-attacks-00), [video](https://youtu.be/IfKgbO74Lt4?t=6054) |
| SEAT @ [IETF 125](https://www.ietf.org/meeting/125/) (relay) | Shenzhen, China (virtual) | 17 Mar, 2026  | [slides](https://datatracker.ietf.org/meeting/125/materials/slides-125-seat-security-analysis-00), [video](https://youtu.be/hX7genEkN7w?t=676) |
| Side meeting @ [IETF 125](https://www.ietf.org/meeting/125/) | Shenzhen, China (virtual) | 16 Mar, 2026  | [slides](https://www.researchgate.net/publication/403474373_Proposed_RG_Confidential_AI) |
| LAKE @ [IETF 125](https://www.ietf.org/meeting/125/) | Shenzhen, China (virtual) | 16 Mar, 2026  | [slides](https://datatracker.ietf.org/meeting/125/materials/slides-125-lake-formal-analysis-of-attested-edhoc-00), [video](https://youtu.be/JzfLpbnhl0A?t=3117) |
| HotRFC @ [IETF 125](https://www.ietf.org/meeting/125/) | Shenzhen, China (virtual) | 15 Mar, 2026  | [slides](https://datatracker.ietf.org/meeting/125/materials/slides-125-hotrfc-sessa-formal-proof-of-insecurity-of-intra-handshake-attestation-00), [video](https://youtu.be/OtOo7Nogisw?t=3514) |
| [IETF 125 Hackathon](https://www.ietf.org/meeting/hackathons/125-hackathon/) | Shenzhen, China (virtual) | 14-15 Mar, 2026  | [Hackathon project](https://wiki.ietf.org/en/meeting/125/hackathon#relay-attacks-in-intra-handshake-attestation-for-confidential-agentic-ai-systems), [slides](https://datatracker.ietf.org/meeting/125/materials/slides-125-hackathon-sessd-relay-attacks-in-intra-handshake-attestation-00), [video](https://youtu.be/62A58qH19MI?t=2270) |
| [CCC Attestation SIG](https://github.com/CCC-Attestation) | Virtual | 10 Feb, 2026  | [slides](https://github.com/muhammad-usama-sardar/CCC-Att-meetings/blob/main/materials/MuhammadUsamaSardar_RelayAttacksGen_20260210.pdf); [video](https://www.youtube.com/watch?v=idqwb0hFlhs&list=PLmfkUJc39uMhZsNGmpx-qD-uCoQyMglIp&t=1061s) |
| [IETF RATS Interim meeting](https://datatracker.ietf.org/meeting/interim-2026-rats-01/session/rats) | Virtual | 9 Feb, 2026  | [slides](https://datatracker.ietf.org/meeting/interim-2026-rats-01/materials/slides-interim-2026-rats-01-sessa-relayattacks-00.pdf), [video](https://youtu.be/gURY61dViPw?t=1474)  |
| [Confidential Computing](https://fosdem.org/2026/schedule/track/confidential-computing/) devroom at [FOSDEM 2026](https://fosdem.org/2026/) | Brussels, Belgium | 31 Jan-1 Feb, 2026  | [abstract](https://fosdem.org/2026/schedule/event/GHGFBM-attestedtls/), [slides](https://fosdem.org/2026/events/attachments/GHGFBM-attestedtls/slides/267432/20260201_60u9e0n.pdf), [video](https://video.fosdem.org/2026/ud6215/GHGFBM-attestedtls.av1.webm) |
| [CCC Attestation SIG](https://github.com/CCC-Attestation) | Virtual | 27 Jan, 2026  | [slides](https://github.com/muhammad-usama-sardar/CCC-Att-meetings/blob/main/materials/MuhammadUsamaSardar_RelayAttacksProposal_20260127.pdf); [video](https://youtu.be/P04tLJcSxfM?list=PLmfkUJc39uMhZsNGmpx-qD-uCoQyMglIp&t=434) |
| [CCC Attestation SIG](https://github.com/CCC-Attestation) | Virtual | 13 Jan, 2026  | [slides](https://github.com/muhammad-usama-sardar/CCC-Att-meetings/blob/main/materials/MuhammadUsamaSardar_RelayAttacks_20260113.pdf); [video](https://youtu.be/cSrCZNyo7_g?list=PLmfkUJc39uMhZsNGmpx-qD-uCoQyMglIp&t=1083) |
| [CCC Attestation SIG](https://github.com/CCC-Attestation) | Virtual | 16 Dec, 2025  | [slides](https://github.com/CCC-Attestation/meetings/blob/main/materials/MuhammadUsamaSardar_Binding_Properties_20251216.pdf); [video](https://youtu.be/w_MrjMeHyP8?list=PLmfkUJc39uMhZsNGmpx-qD-uCoQyMglIp&t=593) |
| [CCC Attestation SIG](https://github.com/CCC-Attestation) | Virtual | 2 Dec, 2025  | [slides](https://github.com/muhammad-usama-sardar/CCC-Att-meetings/blob/main/materials/MuhammadUsamaSardar_Open_Questions_20251202.pdf); [video](https://youtu.be/16aGZ-oZidg?list=PLmfkUJc39uMhZsNGmpx-qD-uCoQyMglIp&t=2920) |
{: title="Evidence of several explanations of vulnerabilities to the authors of vulnerable drafts"}


### Archives
{: #sec-archives }

Since January'26, we have publicly informed the authors of vulnerable drafts {{I-D.fossati-tls-attestation-09}}, {{I-D.fossati-seat-early-attestation}}, and {{I-D.ritz-seat-facts}} and shared our results with the community for review and to raise awareness on high- and critical-severity vulnerabilities and apply appropriate mitigations for the safety of their users:

#### EarlyAttestationResearch (EAR)

##### AAIF Security and Privacy
- [EarlyAttestationBleed](https://lists.aaif.io/g/wg-security-privacy/topic/contribution/121504323)
- [EarlyAttestationTschüss (EAT)](https://lists.aaif.io/g/wg-security-privacy/topic/contribution/121847989)
- [13 CVEs](https://lists.aaif.io/g/wg-security-privacy/topic/contribution_13_new_cves/122762504)
- [5 CVEs](https://lists.aaif.io/g/wg-security-privacy/topic/technical_contribution_5_new/122948404)
- [NemesIIS and Early Attestation](https://lists.aaif.io/g/wg-security-privacy/topic/nemesiis_fingerprinted_4_944/122910753)
- [Claude Desktop fingerprinting and Early Attestation](https://lists.aaif.io/g/wg-security-privacy/topic/claude_desktop_needed_153/122973963)
- [Confidential Computing](https://lists.aaif.io/g/wg-security-privacy/topic/factual_errors_about/122959455)
- [Review checklist PR](https://github.com/aaif/wg-security-and-privacy/pull/64)

##### AAIF Identity and Trust
- [EarlyAttestationBleed](https://lists.aaif.io/g/wg-identity-trust/topic/contribution/121504656)
- [EarlyAttestationTschüss (EAT)](https://lists.aaif.io/g/wg-identity-trust/topic/contribution/121848020)
- [EAT issue](https://github.com/aaif/wg-identity-and-trust/issues/29)
- [13 CVEs](https://lists.aaif.io/g/wg-identity-trust/topic/contribution_13_new_cves/122753357)
- [5 CVEs](https://lists.aaif.io/g/wg-identity-trust/topic/technical_contribution_5_new/122948419)
- [NemesIIS and Early Attestation](https://lists.aaif.io/g/wg-identity-trust/topic/nemesiis_fingerprinted_4_944/122903696)

#### Intra-handshake.fail

##### [IETF](https://www.ietf.org/)
  - [SEAT WG](https://mailarchive.ietf.org/arch/msg/seat/x3eQxFjQFJLceae6l4_NgXnmsDY/)
  - [RATS WG](https://mailarchive.ietf.org/arch/msg/rats/6gbqx0XY8WYrH3Mx4vO8n2-uKgY/)
  - [TLS WG](https://mailarchive.ietf.org/arch/msg/tls/8lyqHh9y7_Lv6b1iXhpUqYrp0M0/)
  - [LAKE WG](https://mailarchive.ietf.org/arch/msg/lake/Tovtl7wgvzwJWT2I2ZwnhoIOnYQ/)
  - [SAAG](https://mailarchive.ietf.org/arch/msg/saag/jBZVk7YySwpaFqydAfxW33kNZPY/)
  - [Practical Cybersecurity list](https://mailarchive.ietf.org/arch/msg/practical-cybersecurity/d65WPaC0WbZRwxTBclnTkf7SmRs/)
  - Agent2agent list [thread1](https://mailarchive.ietf.org/arch/msg/agent2agent/ubz7uXCs--YzuSWyXNNsmWf_tSQ/) and [thread2](https://mailarchive.ietf.org/arch/msg/agent2agent/xHhjA94fzed6ONIvPRgwTT-WRmA/)
  - [DMSC list](https://mailarchive.ietf.org/arch/msg/dmsc/QC2adIcYkxiTlniEcc7ggk86BAY/)
  - [Hackathon](https://mailarchive.ietf.org/arch/msg/hackathon/PIrJ2O_QqcNUAnMIn_Vh22ImWMc/)
  - [126attendees](https://mailarchive.ietf.org/arch/msg/126attendees/V9BKZJ_DGkZPdlnjBaUeyluhbqQ/)

##### [IRTF](https://www.irtf.org/)
  - UFMRG: [thread1](https://mailarchive.ietf.org/arch/msg/ufmrg/ZWK0uMM92OdwlPbgXBvQApDpe5Q/) and [thread2](https://mailarchive.ietf.org/arch/msg/ufmrg/ZRhR7o1HrWxfGDfgRJMR65RBkDE/)
  - CFRG [thread1](https://mailarchive.ietf.org/arch/msg/cfrg/NbxHIw9H_xpSYbgfO_n7lVIFeWs/) and [thread2](https://mailarchive.ietf.org/arch/msg/cfrg/U5YHd91lYjiqCTt9BZyVDNFeUpM/)
  - [DINRG](https://mailarchive.ietf.org/arch/msg/din/_8LE3Ru1xX16hgGJwryMTRwRoaA/)

##### [CCC](https://confidentialcomputing.io/)
  - Attestation SIG: [thread1](https://lists.confidentialcomputing.io/g/attestation/topic/117207133) and [thread2](https://lists.confidentialcomputing.io/g/attestation/message/334)
  - TAC: [thread1](https://lists.confidentialcomputing.io/g/tac/topic/117932193) and [thread2](https://lists.confidentialcomputing.io/g/tac/topic/120068850)

##### [OCP](https://www.opencompute.org/)
  - OCP Security: [message1](https://ocp-all.groups.io/g/OCP-Security/topic/117932716), [message2](https://ocp-all.groups.io/g/OCP-Security/topic/intra_handshake_fail/120069056), [message3](https://ocp-all.groups.io/g/OCP-Security/topic/intra_handshake_fail/120483814) and [message4](https://ocp-all.groups.io/g/OCP-Security/topic/intra_handshake_fail/120524635)

#### EarlyAttestationBleed
- [IRTF UFMRG](https://mailarchive.ietf.org/arch/msg/ufmrg/ZQKdp07P4UeTushAC1q9eBBtp0s/)
- [IETF RATS](https://datatracker.ietf.org/meeting/interim-2026-rats-03/materials/slides-interim-2026-rats-03-sessa-protecting-the-rats-ecosystem-from-critical-severity-vulnerabilities-00)
- [Confidential Computing Consortium (CCC)](https://lists.confidentialcomputing.io/g/attestation/topic/121496347)
- [Agentic AI Foundation (AAIF) Security & Privacy](https://lists.aaif.io/g/wg-security-privacy/topic/contribution/121504323)
- [OCP Security](https://ocp-all.groups.io/g/OCP-Security/message/1263)
- [ProVerif](https://sympa.inria.fr/sympa/arc/proverif/2026-09/msg00000.html)

#### EarlyAttestationTschüss (EAT)

{{EarlyAttestationTschuess}}

- [IRTF CFRG](https://mailarchive.ietf.org/arch/msg/cfrg/_Ol3Ft4PZFrg47Nujxr_xvRgoq4/)
- [Agentic AI Foundation (AAIF) Identity & Trust](https://lists.aaif.io/g/wg-identity-trust/topic/121848020?msg=54#msg54)
- [Confidential Computing Consortium (CCC)](https://lists.confidentialcomputing.io/g/attestation/message/343)
- [Global Alliance for Genomics and Health](https://groups.google.com/a/ga4gh.org/g/gif-open-tre-members/c/hqx1P4bcTT0)
- [Linux Plumbers Conference](https://lpc.events/event/20/contributions/2585/)
- [RIPE](https://ripe93.ripe.net/programme/meeting-plan/sessions/137/GJXMGP/)
- [IRTF UFMRG](https://mailarchive.ietf.org/arch/msg/ufmrg/8RPCf502JFmsBui5rUZw38l76Rk/)
- [Agentic AI Foundation (AAIF) Governance, Risk & Regulatory Alignment Working Group](https://lists.aaif.io/g/wg-governance-risk-regulatory/message/7)
- [Agentic AI Foundation (AAIF) Security & Privacy](https://lists.aaif.io/g/wg-security-privacy/topic/contribution/121847989)
- [OCP Security](https://ocp-all.groups.io/g/OCP-Security/message/1279)

If you know any other relevant mailing list that we should inform for protection of users, please let us know.

# Contributions/Corrections
Contributions/corrections to the draft are welcome at [https://github.com/muhammad-usama-sardar/intra-handshake-fail](https://github.com/muhammad-usama-sardar/intra-handshake-fail).

Auch wenn Sie nur Deutsch sprechen, können Sie gerne ein Ticket auf GitHub auf Deutsch einreichen: [https://github.com/muhammad-usama-sardar/intra-handshake-fail/issues/new](https://github.com/muhammad-usama-sardar/intra-handshake-fail/issues/new).

如果您只会说中文，非常欢迎您通过电子邮件联系第四位作者。我们有成员可以协助翻译您的投稿。

# IANA Considerations

This document has no IANA actions.


--- back

# Acknowledgments
{:numbered="false"}
Acknowledgment does not necessarily imply attestation. It implies that the authors found the feedback and discussion useful in improving the formal analysis, the corresponding paper, or this draft.

This draft benefits from several years of research on attested TLS, in particular some of the recent works mentioned below:

**EarlyAttestationTschüss (EAT)** {{EarlyAttestationTschuess}}

We wish to express our sincere appreciation to the following for their review and discussions:

- Bertrand Foing (Privasys owner)
- Markus Rudy (Edgeless Systems maintainer)
- Sammy Kerata Oina (Cocos AI maintainer)
- Kaya Ercihan (Switch)
- David Kaplan (AMD)
- Elena Reshetova (Intel)
- Artem Bityutskiy (Intel)
- Mateusz Bronk (Intel)
- Rihui Tan (Intel)
- Kubilay Ahmet Küçük (Oxford University D.Phil.)
- Waqas Nawaz (Vision4d)
- Yanping Hu (TU Dresden)
- Thomas Fossati (Nvidia)
- Ilari Liusvaara
- Vladislav Kostitsyn (Alakris)
- Kevin Hammond (Ensurable Systems)
- Marc Molas (MintID)
- Moe Mahhouk

**EarlyAttestationBleed** {{EarlyAttestationBleed}}

We wish to express our sincere appreciation to the following for their review:

- Sammy Kerata Oina (Cocos AI maintainer)
- Drasko Draskovic (Cocos AI owner)
- Markus Rudy (Edgeless Systems maintainer)
- Kaya Ercihan (Switch)
- Jan Kahmen
- Peg Jones
- Bertrand Foing
- Rebekah Overdorf
- Tobias Pulls

**Intra-handshake.fail** {{Intra-handshake.fail}}

We gratefully acknowledge the following for insightful discussions and helpful reviews on {{Intra-handshake.fail}}:

- Eric Rescorla
- Juho Forsén
- Markus Rudy
- Mariam Moustafa
- Bruno Blanchet
- Steve Kremer
- Tjaden Hess
- Martin Thomson
- Yuning Jiang
- Pavel Nikonorov
- Casey Wilson
- Anonymous ESORICS 2026 reviewers
- Marco Anisetti (ESORICS 2026 shepherd)
- Danko Miladinovic
- Rongkuan He
- Peeter Laud
- Stephen Holmes
- Ammara Gul
- Atul Prakash
- Paul Syverson
- Jan Tobias Muehlberg
- John Preuß Mattsson
- Britta Hale
- Werner Staub
- Songbo Bu
- Haowen Song	 		
- Chengxin Huang
- Steve Luo
- Andrew Miller
- Kubilay Ahmet Küçük
- Iman Schrock
- Sophie Schmieg
- Davyd Okaianchenko
- Alistair Woodman
- Göran Selander
- Tom Sato
- Jakub Maria Plutowski
- Martin Friedrich
- Patrick Duggan
- Serhii Nikolaichuk
- Deb Cooley

**Identity Crisis** {{ID-Crisis}}

We would like to thank our co-authors of paper {{ID-Crisis}} for their valuable contributions:

- Mariam Moustafa
- Tuomas Aura

We also gratefully acknowledge the following for insightful discussions and helpful feedback:

- Ionut Mihalcea
- Jean-Marie Jacquet
- Thomas Fossati
- Eric Rescorla
- Hannes Tschofenig
- Yaron Sheffer
- Laurence Lundblade
- Giridhar Mandyam
- Christopher Patton
- Jonathan Hoyland
- Richard Barnes

**refTLS** {{refTLS}}

We sincerely thank the following for the foundational formal model of draft 20 of TLS 1.3 in their work {{refTLS}} that we have used as the foundation of all of this work:

- Karthikeyan Bhargavan
- Bruno Blanchet
- Nadim Kobeissi

**General**

Several others at the IETF, IRTF, CCC, GA4GH, and AAIF have contributed by providing feedback over the years. A non-exhaustive list of contributors is [here](https://datatracker.ietf.org/meeting/126/materials/slides-126-iepg-sessa-05-intra-handshakefail-cve-2026-33697-00#page=17).

Muhammad Usama Sardar is funded by German Research Foundation ("Deutsche Forschungsgemeinschaft.")
