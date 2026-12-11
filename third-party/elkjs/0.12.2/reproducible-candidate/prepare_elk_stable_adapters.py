#!/usr/bin/env python3
"""Candidate-only source transform for nondeterministic GWT lambda numbering.

The exact upstream blob identities are required. Preserve lambda bodies and
types; substitute explicit functional-interface adapters. Publish this script
and resulting upstream diff with corresponding source if adopted.
"""
import argparse
import hashlib
import re
from pathlib import Path

PORT = "plugins/org.eclipse.elk.alg.layered/src/org/eclipse/elk/alg/layered/intermediate/PortListSorter.java"
CONFIG = "plugins/org.eclipse.elk.core/src/org/eclipse/elk/core/LayoutConfigurator.java"


def load(root, path, expected):
    p = root / path
    data = p.read_bytes()
    if hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() != expected:
        raise ValueError("Unexpected upstream blob: " + path)
    return p, data.decode("utf-8")


def once(s, old, new):
    if s.count(old) != 1:
        raise ValueError("Source context drift: " + old)
    return s.replace(old, new)


def block(s, old, interface, return_type, method, parameters):
    if s.count(old) != 1:
        raise ValueError("Source context drift: " + old)
    start = s.index(old) + len(old)
    # These pinned field initializer bodies end at the first closing brace
    # at field indentation. Their nested blocks use deeper indentation.
    end = s.index("\n    };", start)
    body = s[start:end]
    return (s[:start-len(old)] +
            old.split(" = ", 1)[0] + " = new " + interface + "() {\n"
            "        @Override\n        public " + return_type + " " + method + "(" + parameters + ") {"
            + "\n".join(("    " + line.rstrip() if line.strip() else "") for line in body.split("\n"))
            + "\n        }\n    };" + s[end+len("\n    };"):])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("elk_root", type=Path)
    root = parser.parse_args().elk_root
    p,s = load(root, PORT, "5fcdc73c599d126e4a03febba6323658c6965766")
    for name, accessor in [("IN_EDGES", "getIncomingEdges"), ("OUT_EDGES", "getOutgoingEdges")]:
        s = once(s, f"private static final Function<LPort, Iterable<LEdge>> {name} = p -> p.{accessor}();",
                 f"private static final Function<LPort, Iterable<LEdge>> {name} = new Function<LPort, Iterable<LEdge>>() {{\n"
                 f"        @Override\n        public Iterable<LEdge> apply(LPort p) {{\n            return p.{accessor}();\n        }}\n    }};")
    for name in ("CMP_PORT_SIDE","CMP_PORT_DEGREE_EAST_WEST","CMP_FIXED_ORDER_AND_FIXED_POS"):
        s = block(s,f"public static final Comparator<LPort> {name} = (p1, p2) -> {{",
                  "Comparator<LPort>","int","compare","LPort p1, LPort p2")
    if re.search(r"(?m)^\s*(?:private|public) static final .* ->",s):
        raise ValueError("Unexpected field lambda remains")
    p.write_text(s, encoding="utf-8")
    p,s = load(root, CONFIG, "46a683a31037168437d5ce699a1258e18e2ef770")
    for interface, name, element in [("IPropertyHolderOptionFilter","NO_OVERWRITE_HOLDER","IPropertyHolder"),
                                     ("IOptionFilter","NO_OVERWRITE","ElkGraphElement")]:
        s = once(s,f"public static final {interface} {name} = (e, p) -> !e.hasProperty(p);",
                 f"public static final {interface} {name} = new {interface}() {{\n"
                 f"        @Override\n        public boolean accept({element} e, IProperty<?> p) {{\n"
                 "            return !e.hasProperty(p);\n        }\n    };")
    s = block(s,"public static final IOptionFilter OPTION_TARGET_FILTER = (e, property) -> {",
              "IOptionFilter","boolean","accept","ElkGraphElement e, IProperty<?> property")
    p.write_text(s, encoding="utf-8")
    print("Candidate-only adapter transform applied to two pinned upstream files")


if __name__=="__main__":
    main()
