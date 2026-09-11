# Exact custody and recovery contract

The original archive has 44 regular members: the original 43 ready payloads and
the separate exact ready marker. Member names and bytes are unchanged. Files
retain 0444; the separate directory map retains all 19 original directories,
including root, at 0755. Directory entries are represented explicitly in the
member map, not as tar members. These owner-writable directory modes are
historical custody facts, not a claim of immutable filesystem protection.

The supplemental archive has only two regular whole-Git bodies: the reviewed
consumer and library catalog. They were missing as whole files from the
original return. They remain separately labeled, with files 0444 and eight
directories 0555. All ten OPER bodies were original return members; none is
silently supplied or reclassified as original later. Eleven Git mode 100644,
blob SHA1, length and SHA256 identities are bound independently of filesystem
copy modes. No current consumer prose or runtime credential is needed.

Both tar streams contain sorted regular-file names only, GNU tar format,
uid/gid/mtime zero and blank owner names, with no links or PAX headers.
Adjacent JSON maps pin every member and complete directory metadata. Gzip
uses an empty filename, mtime 0 and level 9. Exact retained compressed hashes bind
the supplied products. Reproduction checks exact decoded tar/member/report
identity; compressed equality is a separately reported observation and may
depend on Python/zlib version. No cross-version compressed-byte promise is made.

The recovery source uses only the standard library and adjacent retained
assets. With no output option it checks custody identities without writing.
Its optional --extract-to reconstructs original_return and supplemental_inputs;
its optional --repack-to writes the two archives and two report gzip copies.
Each option requires a fresh destination whose parent already exists. The
destination is explicitly 0700. Repacked files are 0444; extraction restores
each archived file and mapped directory mode exactly. It never executes the
original extract/render/examiner/operating helpers, opens a PDF/image viewer,
follows an archived private path or uses an old repository object.

Validation precedes optional output creation, but output is not transactional.
A later filesystem or compression error may leave a partial fresh directory;
the helper neither rolls it back nor overwrites an existing destination. Its
ordinary pathname/leaf checks do not authenticate ancestors, eliminate races,
certify a live runtime, or grant a symlink-race security guarantee. Reading
and writing all bytes may consume memory proportional to the retained assets.

The source was adapted from the previously accepted Tree custody helper,
SHA256 669a8a2a386e851ebfad7c6bd5c55bd007d4a06f51f8302718da68e0d920ca73.
The adaptation changes the identity and actual 44+2/19+8 contract, original
ready/INPUT/OPER routes, five partial-byte slices plus one LF slice, original
OPER membership, and explicit fresh-output modes. It does not turn a
source-facing review into proof or consumer-application verification.

The source findings attach only to the archived subject and its exact 376-byte
consumer fragment. L346 at the normal corpus path remains outside that
assessment and is not changed. Direct binary-2n remains PARTIAL with a bounded
unlocated-statement finding; no proof, application, parameter/length bridge,
historical-reading certification or tier follows from retaining these bytes.
