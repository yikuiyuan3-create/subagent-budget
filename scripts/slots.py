#!/usr/bin/env python3
"""Compute how many independent groups can start now. No I/O except CLI."""
import argparse
import json

MAX_SUBAGENTS = 128


def count(value):
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError("数量不能为负数")
    return number


def main():
    parser = argparse.ArgumentParser(description="计算本轮可新增的子任务数量，不启动任务。")
    parser.add_argument("--pending", type=count, required=True, help="未派发的独立组数")
    parser.add_argument("--running", type=count, required=True, help="在途子任务总数，不含主线程")
    parser.add_argument("--target", type=count, default=6, help="本批目标并发，默认 6")
    parser.add_argument("--limit", type=count, default=MAX_SUBAGENTS, help="用户允许的并发上限")
    capacity = parser.add_mutually_exclusive_group(required=True)
    capacity.add_argument("--slots", type=count, help="包括主线程的总名额")
    capacity.add_argument("--free", type=count, help="已扣除占用后可新增的空位")
    args = parser.parse_args()
    if args.slots == 0:
        parser.error("--slots 至少为 1，包含主线程")
    free = args.free if args.free is not None else max(0, args.slots - 1 - args.running)
    ceiling = min(args.target, args.limit, MAX_SUBAGENTS)
    start = min(args.pending, free, max(0, ceiling - args.running))
    print(json.dumps({"start_now": start, "remaining": args.pending - start,
                      "running_after_start": args.running + start}))


if __name__ == "__main__":
    main()
