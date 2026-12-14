#!/usr/bin/env python3
"""Zero-dependency CLI client for the FastTrack Literature Streamable HTTP MCP server."""

import argparse
import json
import sys
import urllib.error
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_MCP_URL = "https://literature.researchfasttrack.com/mcp"


def mcp_rpc(method: str, params: Optional[Dict[str, Any]] = None, url: str = DEFAULT_MCP_URL, timeout: int = 60) -> Dict[str, Any]:
    payload = json.dumps(
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": method,
            "params": params or {},
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=payload,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "antigravity-fasttrack-skill/1.0",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            content_type = resp.headers.get("Content-Type", "")
            raw = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code} from {url}: {body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Network error contacting {url}: {exc}") from exc

    if "text/event-stream" in content_type or raw.lstrip().startswith(("event:", "data:")):
        last_msg: Optional[Dict[str, Any]] = None
        for line in raw.splitlines():
            line = line.strip()
            if line.startswith("data:"):
                data_str = line[len("data:") :].strip()
                if data_str:
                    last_msg = json.loads(data_str)
        if last_msg is None:
            raise RuntimeError(f"No JSON-RPC data event received from {url}: {raw[:500]}")
        msg = last_msg
    else:
        msg = json.loads(raw)

    if "error" in msg:
        raise RuntimeError(f"MCP JSON-RPC error: {json.dumps(msg['error'])}")
    return msg.get("result", {})


def call_tool(name: str, arguments: Dict[str, Any], url: str = DEFAULT_MCP_URL, timeout: int = 60) -> Any:
    clean_args = {k: v for k, v in arguments.items() if v is not None}
    result = mcp_rpc("tools/call", {"name": name, "arguments": clean_args}, url=url, timeout=timeout)
    if result.get("isError"):
        raise RuntimeError(f"Tool '{name}' returned error: {json.dumps(result)}")

    contents = result.get("content", [])
    if len(contents) == 1 and contents[0].get("type") == "text":
        text = contents[0].get("text", "")
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            return text
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Query the FastTrack Literature MCP server (250M+ papers via OpenAlex, Semantic Scholar, and Crossref)."
    )
    parser.add_argument("--url", default=DEFAULT_MCP_URL, help="MCP endpoint URL")
    parser.add_argument("--timeout", type=int, default=60, help="HTTP timeout in seconds")

    sub = parser.add_subparsers(dest="command", required=True)

    # list_tools
    sub.add_parser("list_tools", help="List available tools and schemas from the live MCP server")

    # call (generic)
    p_call = sub.add_parser("call", help="Call any MCP tool with a raw JSON arguments object")
    p_call.add_argument("tool_name", help="MCP tool name")
    p_call.add_argument("json_args", nargs="?", default="{}", help="JSON object string of tool arguments")

    # 1. search_papers
    p_search = sub.add_parser("search_papers", help="Search ~250M papers across OpenAlex + Semantic Scholar")
    p_search.add_argument("query", help="Keywords or full-sentence research question")
    p_search.add_argument("--year-from", type=int, default=None, help="Minimum publication year")
    p_search.add_argument("--year-to", type=int, default=None, help="Maximum publication year")
    p_search.add_argument("--type", default=None, help="Publication type, e.g. 'article' or 'review'")
    p_search.add_argument("--oa-only", action="store_true", help="Restrict to open-access papers")
    p_search.add_argument("--limit", type=int, default=20, help="Results per page (default: 20)")
    p_search.add_argument("--page", type=int, default=1, help="Page number (default: 1)")
    p_search.add_argument(
        "--study-design",
        default=None,
        help="Study design filter: rct, clinical-trial, observational, case-report, systematic-review, meta-analysis, protocol (comma-separated)",
    )

    # 2. get_paper
    p_paper = sub.add_parser("get_paper", help="Fetch merged metadata, TLDR, retraction flag, and citation trajectory by DOI or OpenAlex ID")
    p_paper.add_argument("id", help="DOI (e.g. 10.1038/...) or OpenAlex ID (e.g. W4403365399)")

    # 3. verify_reference
    p_verify = sub.add_parser("verify_reference", help="Verify a DOI or full messy citation string against Crossref")
    p_verify.add_argument("citation", help="DOI or full reference string to audit")

    # 4. get_references
    p_refs = sub.add_parser("get_references", help="Backward snowball: list references cited by a paper")
    p_refs.add_argument("id", help="DOI or OpenAlex ID")
    p_refs.add_argument("--limit", type=int, default=20, help="Max references to return (default: 20)")

    # 5. get_citations
    p_cites = sub.add_parser("get_citations", help="Forward snowball: list papers citing a paper (most-cited first)")
    p_cites.add_argument("id", help="DOI or OpenAlex ID")
    p_cites.add_argument("--limit", type=int, default=20, help="Max citing papers to return (default: 20)")

    # 6. recommend_similar
    p_rec = sub.add_parser("recommend_similar", help="Find nearest-neighbor papers similar to one or more seed papers")
    p_rec.add_argument("ids", nargs="+", help="One or more DOIs or OpenAlex IDs")
    p_rec.add_argument("--limit", type=int, default=10, help="Max recommendations (default: 10)")

    # 7. get_journal_profile
    p_journal = sub.add_parser("get_journal_profile", help="Get journal volume, OA/APC status, DOAJ listing, and SCImago SJR quartiles")
    p_journal.add_argument("journal", help="Journal name or ISSN")

    # 8. run_duplication_test
    p_dup = sub.add_parser("run_duplication_test", help="Find closest published papers (and systematic reviews/protocols) to test novelty")
    p_dup.add_argument("question", help="Candidate research question")
    p_dup.add_argument("--mode", choices=["general", "sr"], default="general", help="Use 'sr' for systematic review PICO check")
    p_dup.add_argument("--year-from", type=int, default=None, help="Minimum publication year")
    p_dup.add_argument("--limit", type=int, default=10, help="Max nearest neighbours (default: 10)")

    # 9. map_topic_debate
    p_debate = sub.add_parser("map_topic_debate", help="Map recent paper clusters and shared co-citation foundations on a topic")
    p_debate.add_argument("topic", help="Research topic")
    p_debate.add_argument("--window-years", type=int, default=3, help="Recent window in years (default: 3)")
    p_debate.add_argument("--limit", type=int, default=15, help="Max recent papers (default: 15)")

    # 10. check_gap_saturation
    p_gap = sub.add_parser("check_gap_saturation", help="Plot per-year original-study publication curve on a candidate gap")
    p_gap.add_argument("gap_statement", help="Candidate research gap statement")
    p_gap.add_argument("--window-years", type=int, default=10, help="Lookback window in years (default: 10)")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.command == "list_tools":
            out = mcp_rpc("tools/list", {}, url=args.url, timeout=args.timeout)
        elif args.command == "call":
            parsed_args = json.loads(args.json_args)
            out = call_tool(args.tool_name, parsed_args, url=args.url, timeout=args.timeout)
        elif args.command == "search_papers":
            out = call_tool(
                "search_papers",
                {
                    "query": args.query,
                    "year_from": args.year_from,
                    "year_to": args.year_to,
                    "type": args.type,
                    "oa_only": args.oa_only,
                    "limit": args.limit,
                    "page": args.page,
                    "study_design": args.study_design,
                },
                url=args.url,
                timeout=args.timeout,
            )
        elif args.command == "get_paper":
            out = call_tool("get_paper", {"id": args.id}, url=args.url, timeout=args.timeout)
        elif args.command == "verify_reference":
            out = call_tool("verify_reference", {"citation": args.citation}, url=args.url, timeout=args.timeout)
        elif args.command == "get_references":
            out = call_tool("get_references", {"id": args.id, "limit": args.limit}, url=args.url, timeout=args.timeout)
        elif args.command == "get_citations":
            out = call_tool("get_citations", {"id": args.id, "limit": args.limit}, url=args.url, timeout=args.timeout)
        elif args.command == "recommend_similar":
            out = call_tool("recommend_similar", {"ids": args.ids, "limit": args.limit}, url=args.url, timeout=args.timeout)
        elif args.command == "get_journal_profile":
            out = call_tool("get_journal_profile", {"journal": args.journal}, url=args.url, timeout=args.timeout)
        elif args.command == "run_duplication_test":
            out = call_tool(
                "run_duplication_test",
                {
                    "question": args.question,
                    "mode": args.mode,
                    "year_from": args.year_from,
                    "limit": args.limit,
                },
                url=args.url,
                timeout=args.timeout,
            )
        elif args.command == "map_topic_debate":
            out = call_tool(
                "map_topic_debate",
                {"topic": args.topic, "window_years": args.window_years, "limit": args.limit},
                url=args.url,
                timeout=args.timeout,
            )
        elif args.command == "check_gap_saturation":
            out = call_tool(
                "check_gap_saturation",
                {"gap_statement": args.gap_statement, "window_years": args.window_years},
                url=args.url,
                timeout=args.timeout,
            )
        else:
            parser.error(f"Unknown command: {args.command}")
            return 2

        if isinstance(out, str):
            print(out)
        else:
            print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
