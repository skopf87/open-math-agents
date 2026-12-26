"""Lossless value sharing for the data field of a Wiki research packet."""
import json


def encode(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def pack(data):
    # Store only repeated long strings. Escape any source object resembling a reference.
    counts = {}

    def visit(value):
        if isinstance(value, str) and len(value) >= 80:
            counts[value] = counts.get(value, 0) + 1
        elif isinstance(value, (list, dict)):
            for child in value if isinstance(value, list) else value.values():
                visit(child)

    visit(data)
    index = {text: i for i, text in enumerate(t for t, n in counts.items() if n > 1)}
    if not index:
        return None

    def replace(value):
        if isinstance(value, str) and value in index:
            return {"$text": index[value]}
        if isinstance(value, list):
            return [replace(x) for x in value]
        if isinstance(value, dict):
            return {("$" + k if k.startswith("$") else k): replace(v) for k, v in value.items()}
        return value

    return {"strings": list(index), "sources": replace(data)}


def compact(packet):
    packed = pack(packet["data"])
    if packed is None:
        return packet
    candidate = dict(packet, data=packed, encoding="shared-strings-v1")
    return candidate if len(encode(candidate).encode()) < len(encode(packet).encode()) else packet


def expand(packet):
    if packet.get("encoding") != "shared-strings-v1":
        return packet
    packed = packet["data"]

    def restore(value):
        if isinstance(value, list):
            return [restore(x) for x in value]
        if isinstance(value, dict):
            if set(value) == {"$text"}:
                return packed["strings"][value["$text"]]
            return {(k[1:] if k.startswith("$$") else k): restore(v) for k, v in value.items()}
        return value

    result = dict(packet, data=restore(packed["sources"]))
    del result["encoding"]
    return result


if __name__ == "__main__":
    import sys
    print(encode(expand(json.load(sys.stdin))))
