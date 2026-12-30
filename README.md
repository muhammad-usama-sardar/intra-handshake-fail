<!-- regenerate: off (set to off if you edit this file) -->

# Early Attestation Ecosystem Considered Very Harmful

This is the working area for the individual Internet-Draft draft-intra-handshake-fail.

## Quick Start Guide

> [!NOTE]
> [Vulnerability database](https://muhammad-usama-sardar.github.io/) with filters is probably the best starting point.

- [Slides and recordings](https://datatracker.ietf.org/doc/html/draft-intra-handshake-fail#name-recordings) are also a good starting point.

## Quick links

* [Editor's Copy](https://muhammad-usama-sardar.github.io/intra-handshake-fail/#go.draft-intra-handshake-fail.html)
* [Datatracker Page](https://datatracker.ietf.org/doc/draft-intra-handshake-fail)
* [Individual Draft](https://datatracker.ietf.org/doc/html/draft-intra-handshake-fail)
* [Compare Editor's Copy to Individual Draft](https://muhammad-usama-sardar.github.io/intra-handshake-fail/#go.draft-intra-handshake-fail.diff)


## Research Papers

- ID-Crisis: [ASIA CCS'26 Paper](https://dl.acm.org/doi/10.1145/3779208.3785387) and [ProVerif artifacts](https://github.com/CCC-Attestation/formal-spec-id-crisis)
- Intra-handshake.fail: [ESORICS'26 Paper](https://www.researchgate.net/publication/408219182_Intra-handshakefail_CVE-2026-33697_High-severity_CVE_in_Attested_TLS) and [ProVerif artifacts](https://github.com/muhammad-usama-sardar/intra-handshake.fail)
- EarlyAttestationBleed: [Paper](https://www.researchgate.net/publication/414529199_EarlyAttestationBleed_Three_Critical-severity_Vulnerabilities_of_CVSS_90_in_Confidential_Computing)
- EarlyAttestationTschüss (EAT): [Paper](https://www.researchgate.net/publication/417343302_EarlyAttestationTschuss_EAT)

## Starting points for new contributors

### Formal methods community

- Papers and ProVerif artifacts may be the best starting point. 

### AI/ML community

- [Section 14.4 of the draft](https://datatracker.ietf.org/doc/html/draft-intra-handshake-fail#name-implications-of-findings-for-a) may be the best starting point.

### AI Governance and Legal communities

- [Section 14.4 of the draft](https://datatracker.ietf.org/doc/html/draft-intra-handshake-fail#name-implications-of-findings-for-a) may be the best starting point.

### Systems community

- [Section 4.1 of the draft](https://datatracker.ietf.org/doc/html/draft-intra-handshake-fail#name-low-level-mapping-of-the-sy) may be a good starting point.

## Contributing

We welcome contributions as PRs (and issues in case you don't have proposed text) in this repo.

See the
[guidelines for contributions](https://github.com/muhammad-usama-sardar/intra-handshake-fail/blob/main/CONTRIBUTING.md).

The contributing file also has tips on how to make contributions, if you
don't already know how to do that.

## Guidelines for Authors/Contributors

### Usage of AI

We kindly ask you to declare usage of AI as precisely as you can in the description of your PR. Regardless of whether it is AI-written or AI-assisted, you agree to take responsibility for the text you propose, and try to answer any question that the reviewers may have.

### Latest draft

In addition to the [latest published draft](https://datatracker.ietf.org/doc/draft-intra-handshake-fail), we kindly ask you to check the [Editor's Copy to Individual Draft](https://muhammad-usama-sardar.github.io/intra-handshake-fail/#go.draft-intra-handshake-fail.diff).


### Path to Authorship

We warmly welcome new authors from multiple domains, including governance, formal methods, systems engineering, TLS, RATS, etc. Note that authorship is a long-term editorial responsibility. This is generally on a trust basis and the requirements are:

- **Option 1**: You have reviewed the latest published version and agree to make substantive contributions to the draft in the future. Simply submit a PR adding (at least):
  - your name,
  - affiliation, and
  - email address.

In the PR description, write briefly your relevance and how you would like to contribute.
- **Option 2**: If you already have proposed changes, please submit these changes as part of your PR adding yourself as author with the above fields.

> [!WARNING]
> Being a co-author of this draft does not necessarily give you access to the vulnerabilities under responsible disclosure. In general, these disclosures are kept limited to the finders. Typically, finders only share the number of vulnerabilities without disclosing the details of the vulnerability.

> [!NOTE]
> For PRs, we kindly ask you to follow the style of one sentence per line.
> This makes it easier for future tracking on what has changed in the upcoming PRs.

### What to expect after submitting PR

> [!CAUTION]
> In principle, we work on a voluntary and "mutual respect" basis. That is, there is no obligation to review, and authors work according to their own convenience/availability/priority.

> [!NOTE]
> We also expect respect from the one submitting the PR. That includes keeping the PR focused, precise, and concise. Long PRs do not automatically justify authorship. A short, precise, concise, relevant PR suffices. We do not count the number of lines, rather the substantive content. As an example, a single sentence of technical substance is sufficient, while several paragraphs of no technical substance are not.

Nevertheless, unless a PR is huge, it usually starts getting reviews within hours of publishing and is merged within a few days in general.


## Guidelines for Reviewers 

Decisions are made based on rough consensus of the authors and community feedback. As the number of authors increases, the coordination may become challenging. To streamline the review process, here is how we interpret the three PR review options:

- **Comment**: We interpret this as a general clarification which is good to have, but not blocking the merging of PR. 
- **Approve**: We interpret this as explicit approval that you agree the PR to be merged. 
- **Request changes**: You place a BLOCK, i.e., you believe it should not be merged until your comments are addressed. Ideally, a BLOCK can only be lifted by the reviewer who placed it. If that reviewer becomes unavailable, or if the disagreement cannot be resolved, another author may help resolve the matter through discussion and rough consensus. Any such decision should be documented, including the reasoning for lifting the BLOCK. Please use BLOCK only if you STRONGLY disagree with the PR.

Note that in general, your approval is considered to hold even if some commits are made later to address comments of other reviewers. If a later edit changes the substance of an already reviewed decision, PR author is encouraged to briefly describe what changed and tag the affected reviewers before relying on their earlier approval. If a reviewer feels that a new commit has invalidated the previous approval, feel free to change your decision and explain it.

Generally, if there are two approvals and no BLOCK, we merge PRs. So if you have concerns, please raise them early. Merging does not preclude further discussion on the PR. Further discussion can continue in a new PR.

> [!NOTE]
> For selection of the above 3 options, use "Submit review" feature of GitHub. 
> For example, see [this](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/approving-a-pull-request-with-required-reviews) for approval. 

> [!CAUTION]
> Different rules apply to the work that is to be disseminated to other defenders on an urgent basis. For example, the issuance of new GHSAs/CVEs should be urgently published, since there is typically nothing to review here because it is a statement of the data from the GHSA/CVE. Based on this information, other defenders can immediately take actions to protect their users by applying the patches to their implementations. The core technical team actively working on the security analysis can directly push to the main branch and publish the draft to make the published vulnerability available to these defenders.

The core technical team actively working on the security analysis can always make exceptions depending on certain circumstances, for example disclosing an issue that has been openly discussed in the community for long time and is known publicly or comes from previous research literature.

If you ever have any concerns about any merged PR or commit on the main, you are very welcome to propose a new PR with your proposed fix.

> [!NOTE]
> Disclosure of AI usage applies to each comment in the repo.

## Command Line Usage

Formatted text and HTML versions of the draft can be built using `make`.

```sh
$ make
```

Command line usage requires that you have the necessary software installed.  See
[the instructions](https://github.com/martinthomson/i-d-template/blob/main/doc/SETUP.md).