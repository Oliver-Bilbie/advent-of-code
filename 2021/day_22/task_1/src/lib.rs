use wasm_bindgen::prelude::*;

type Position = (i32, i32, i32);
type Range = (Position, Position);

struct Operation {
    turn_on: bool,
    range: Range,
}

fn result(input: &str) -> u64 {
    let mut on_intervals = Vec::new();

    for ln in input.lines() {
        let instruction = match read_instruction(ln) {
            Some(v) => v,
            None => continue,
        };
        let mut next_on_intervals = vec![];
        if instruction.turn_on {
            next_on_intervals.push(instruction.range);
        }

        for interval in on_intervals {
            let keep = match find_overlap(instruction.range, interval) {
                Some(overlap) => split_range(interval, overlap),
                None => vec![interval],
            };
            next_on_intervals.extend(keep);
        }

        on_intervals = next_on_intervals;
    }

    on_intervals.iter().map(|rng| get_area(rng)).sum()
}

fn find_overlap(r1: Range, r2: Range) -> Option<Range> {
    let start = (r1.0.0.max(r2.0.0), r1.0.1.max(r2.0.1), r1.0.2.max(r2.0.2));
    let end = (r1.1.0.min(r2.1.0), r1.1.1.min(r2.1.1), r1.1.2.min(r2.1.2));

    if start.0 > end.0 || start.1 > end.1 || start.2 > end.2 {
        None
    } else {
        Some((start, end))
    }
}

fn split_range(keep: Range, remove: Range) -> Vec<Range> {
    let mut children = Vec::new();
    let ((kx1, ky1, kz1), (kx2, ky2, kz2)) = keep;
    let ((rx1, ry1, rz1), (rx2, ry2, rz2)) = remove;

    // +/- x, full y and z of keep
    if kx1 < rx1 {
        children.push(((kx1, ky1, kz1), (rx1 - 1, ky2, kz2)));
    }
    if rx2 < kx2 {
        children.push(((rx2 + 1, ky1, kz1), (kx2, ky2, kz2)));
    }

    // +/- y, x limited to remove so there is no x offset
    if ky1 < ry1 {
        children.push(((rx1, ky1, kz1), (rx2, ry1 - 1, kz2)));
    }
    if ry2 < ky2 {
        children.push(((rx1, ry2 + 1, kz1), (rx2, ky2, kz2)));
    }

    // +/- z, x and y limited to remove so there is no x or y offset
    if kz1 < rz1 {
        children.push(((rx1, ry1, kz1), (rx2, ry2, rz1 - 1)));
    }
    if rz2 < kz2 {
        children.push(((rx1, ry1, rz2 + 1), (rx2, ry2, kz2)));
    }

    children
}

fn get_area(r: &Range) -> u64 {
    (r.1.0 - r.0.0 + 1) as u64 * (r.1.1 - r.0.1 + 1) as u64 * (r.1.2 - r.0.2 + 1) as u64
}

fn read_instruction(ln: &str) -> Option<Operation> {
    let (turn_on_str, rest) = ln.split_once(' ').unwrap();
    let turn_on = match turn_on_str {
        "on" => true,
        "off" => false,
        _ => panic!("invalid operation: \"{}\"", turn_on_str),
    };
    let ranges: Vec<(i32, i32)> = rest.splitn(3, ',').map(|rng| read_range(rng)).collect();
    let range = (
        (ranges[0].0, ranges[1].0, ranges[2].0),
        (ranges[0].1, ranges[1].1, ranges[2].1),
    );
    if out_of_range(range) {
        return None;
    }
    Some(Operation { turn_on, range })
}

fn out_of_range(rng: Range) -> bool {
    for n in [rng.0.0, rng.0.1, rng.0.2, rng.1.0, rng.1.1, rng.1.2] {
        if n.abs() > 50 {
            return true;
        }
    }
    false
}

fn read_range(rng: &str) -> (i32, i32) {
    let (_, rest) = rng.split_once('=').unwrap();
    let (start, end) = rest.split_once("..").unwrap();
    (start.parse().unwrap(), end.parse().unwrap())
}

#[wasm_bindgen]
pub fn solve(input: &str) -> String {
    return format!("{} cubes are on", result(input));
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn it_solves_the_example() {
        let input = std::fs::read_to_string("../test_input.txt").unwrap();
        assert_eq!(result(&input), 590784);
    }
}
