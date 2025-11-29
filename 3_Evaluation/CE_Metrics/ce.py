import collections


def calculate_precision(references, candidate):
    best_p = 0.0
    cand_counts = collections.Counter(candidate)

    for ref in references:
        ref_counts = collections.Counter(ref)
        overlap = sum((cand_counts & ref_counts).values())

        if len(candidate) > 0:
            p = overlap / len(candidate)
        else:
            p = 0.0

        if p > best_p:
            best_p = p

    return best_p


def calculate_recall(references, candidate):
    best_r = 0.0
    cand_counts = collections.Counter(candidate)

    for ref in references:
        ref_counts = collections.Counter(ref)
        overlap = sum((cand_counts & ref_counts).values())

        if len(ref) > 0:
            r = overlap / len(ref)
        else:
            r = 0.0

        if r > best_r:
            best_r = r

    return best_r


def calculate_f1(references, candidate):
    best_f1 = 0.0
    cand_counts = collections.Counter(candidate)

    for ref in references:
        ref_counts = collections.Counter(ref)
        overlap = sum((cand_counts & ref_counts).values())

        if len(candidate) > 0:
            p = overlap / len(candidate)
        else:
            p = 0.0

        if len(ref) > 0:
            r = overlap / len(ref)
        else:
            r = 0.0

        if p + r > 0:
            f1 = 2 * p * r / (p + r)
        else:
            f1 = 0.0

        if f1 > best_f1:
            best_f1 = f1

    return best_f1
