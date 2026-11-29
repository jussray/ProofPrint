"""Offline, evidence-only comparison of owner-approved artifact bytes."""
import hashlib
import re

MAX_BYTES = 1_000_000


def fingerprint(data):
    if not isinstance(data, bytes) or len(data) > MAX_BYTES:
        raise ValueError('Expected bytes of at most 1000000 bytes')
    return hashlib.sha256(data).hexdigest()


def _tokens(data):
    try:
        return set(re.findall(r'\w+|[^\w\s]', data.decode('utf-8')))
    except UnicodeDecodeError:
        return None


def compare(source, candidate):
    a, b = fingerprint(source), fingerprint(candidate)
    left, right = _tokens(source), _tokens(candidate)
    similarity = None
    if left is not None and right is not None and left | right:
        similarity = len(left & right) / len(left | right)
    return {
        'schema': 'proofprint.comparison.v1',
        'source_sha256': a,
        'candidate_sha256': b,
        'result': 'EXACT_BYTES' if source == candidate else 'DIFFERENT_BYTES',
        'token_similarity': similarity,
        'ownership_verified': False,
        'can_authorize': False,
    }
