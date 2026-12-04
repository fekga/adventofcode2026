from core import *


def grouper(iterable, n, *, fillvalue=None):
    iterators = [iter(iterable)] * n
    return zip_longest(*iterators, fillvalue=fillvalue)


def count(barcode: str):
    total = len(barcode)
    for k in range(1, len(barcode) + 1):
        if k > total:
            break
        seq = "?" * k
        badbatch = False
        for batch in grouper(barcode, n=k, fillvalue="?"):
            batch = "".join(batch)

            if all(c == "?" for c in batch):
                continue
            for a, b in zip(seq, batch):
                if a != "?" and b != "?" and a != b:
                    badbatch = True
                    break
            if badbatch:
                break
            seq = batch
        if not badbatch and len(seq) < total:
            total = len(seq)
    return total


def main() -> None:
    data = load().strip()
    barcodes = data.split()
    print(sum(map(count, barcodes)))
    print(count("".join(barcodes)))
