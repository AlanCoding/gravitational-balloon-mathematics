from __future__ import annotations

import argparse
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from hab_sphere.physics import MATERIAL_PRESETS, temperatures
from hab_sphere.solve import solve_qppp_max

MIN_VALID_R_KM = 0.1


def _eps_tag(epsilon: float) -> str:
    return str(epsilon).replace(".", "p")


def _parse_h_i(h_i_str: str) -> float:
    s = h_i_str.strip().lower()
    if s in {"inf", "+inf", "infinity", "+infinity"}:
        return math.inf
    return float(h_i_str)


def _radius_grid(R_min_km: float, R_max_km: float, N: int, scale: str) -> np.ndarray:
    if scale == "linear":
        return np.linspace(R_min_km * 1_000.0, R_max_km * 1_000.0, N)
    return np.geomspace(R_min_km * 1_000.0, R_max_km * 1_000.0, N)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Sanity plot: temperatures versus radius for a single material."
    )
    parser.add_argument("--material", choices=sorted(MATERIAL_PRESETS.keys()), default="steel")
    parser.add_argument("--p", type=float, default=101325.0)
    parser.add_argument("--sigma_allow", type=float, default=None)
    parser.add_argument("--k", type=float, default=None)
    parser.add_argument("--epsilon", type=float, default=0.8)
    parser.add_argument("--T_space", type=float, default=3.0)
    parser.add_argument("--T_in_max", type=float, default=303.0)
    parser.add_argument("--h_i", type=str, default="inf")
    parser.add_argument("--q_expected", type=float, default=0.023)
    parser.add_argument("--R_min_km", type=float, default=0.1)
    parser.add_argument("--R_max_km", type=float, default=200.0)
    parser.add_argument("--N", type=int, default=500)
    parser.add_argument("--R_scale", choices=["linear", "log"], default="log")
    parser.add_argument("--out_dir", type=Path, default=None)
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    if args.R_min_km < MIN_VALID_R_KM:
        raise ValueError(
            f"R_min_km must be >= {MIN_VALID_R_KM} km (100 m) for model validity; got {args.R_min_km}"
        )
    if args.R_max_km <= args.R_min_km:
        raise ValueError(f"R_max_km must be greater than R_min_km; got {args.R_max_km} <= {args.R_min_km}")

    mat = MATERIAL_PRESETS[args.material]
    sigma_allow = mat.sigma_allow if args.sigma_allow is None else args.sigma_allow
    k = mat.k if args.k is None else args.k
    h_i = _parse_h_i(args.h_i)
    out_dir = args.out_dir if args.out_dir is not None else Path(args.material)
    out_dir.mkdir(parents=True, exist_ok=True)

    R_m = _radius_grid(args.R_min_km, args.R_max_km, args.N, args.R_scale)
    R_km = R_m / 1000.0

    T_in_surf = np.zeros_like(R_m)
    T_air = np.zeros_like(R_m)
    T_out = np.zeros_like(R_m)

    for i, r in enumerate(R_m):
        t_in_surf, t_air, t_out = temperatures(
            R_m=float(r),
            qppp=args.q_expected,
            p=args.p,
            sigma_allow=sigma_allow,
            k=k,
            epsilon=args.epsilon,
            T_space=args.T_space,
            h_i=h_i,
        )
        T_in_surf[i] = t_in_surf
        T_air[i] = t_air
        T_out[i] = t_out

    fig, ax = plt.subplots(figsize=(9, 5.2))
    ax.plot(R_km, T_out, label="Outer wall temperature T_out")
    ax.plot(R_km, T_in_surf, label="Inner wall temperature T_in,surf at q_expected")
    ax.axhline(args.T_in_max, linestyle="--", label=f"Inner temperature target T_in_max = {args.T_in_max:g} K")
    if not math.isinf(h_i):
        ax.plot(R_km, T_air, label="Interior air temperature T_air at q_expected")
    ax.set_xscale(args.R_scale)
    ax.set_xlabel("R (km)")
    ax.set_ylabel("Temperature (K)")
    ax.set_title(f"Temperature (fixed q''') vs Radius ({args.material}, eps={args.epsilon:g})")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(loc="center left", bbox_to_anchor=(0.02, 0.5), framealpha=0.9)
    fig.tight_layout()

    out_path_fixed = out_dir / f"temperature_sanity_fixed_{args.material}_eps{_eps_tag(args.epsilon)}.png"
    fig.savefig(out_path_fixed, dpi=160)
    plt.close(fig)
    print(f"Wrote {out_path_fixed}")

    qppp_max = np.array(
        [
            solve_qppp_max(
                R_m=float(r),
                T_in_max=args.T_in_max,
                target="inner_surface",
                p=args.p,
                sigma_allow=sigma_allow,
                k=k,
                epsilon=args.epsilon,
                T_space=args.T_space,
                h_i=h_i,
            )
            for r in R_m
        ]
    )
    qppp_eff = np.minimum(args.q_expected, qppp_max)
    constrained_mask = qppp_max < args.q_expected

    T_in_surf_eff = np.zeros_like(R_m)
    T_air_eff = np.zeros_like(R_m)
    T_out_eff = np.zeros_like(R_m)
    for i, r in enumerate(R_m):
        t_in_surf, t_air, t_out = temperatures(
            R_m=float(r),
            qppp=float(qppp_eff[i]),
            p=args.p,
            sigma_allow=sigma_allow,
            k=k,
            epsilon=args.epsilon,
            T_space=args.T_space,
            h_i=h_i,
        )
        T_in_surf_eff[i] = t_in_surf
        T_air_eff[i] = t_air
        T_out_eff[i] = t_out

    fig2, ax2 = plt.subplots(figsize=(9, 5.2))
    ax2.plot(R_km, T_out_eff, label="Outer wall temperature T_out (piecewise)")
    ax2.plot(R_km, T_in_surf_eff, label="Inner wall temperature T_in,surf (piecewise)")
    ax2.axhline(args.T_in_max, linestyle="--", label=f"Inner temperature target T_in_max = {args.T_in_max:g} K")
    if np.any(constrained_mask):
        ax2.fill_between(
            R_km,
            0.0,
            1.0,
            where=constrained_mask,
            transform=ax2.get_xaxis_transform(),
            alpha=0.12,
            label="Thermally limited region",
        )
    if not math.isinf(h_i):
        ax2.plot(R_km, T_air_eff, label="Interior air temperature T_air (piecewise)")

    ax2.set_xscale(args.R_scale)
    ax2.set_xlabel("R (km)")
    ax2.set_ylabel("Temperature (K)")
    ax2.set_title(f"Temperature (piecewise thermal-limited) vs Radius ({args.material}, eps={args.epsilon:g})")
    ax2.grid(True, which="both", alpha=0.3)
    ax2.legend(loc="center left", bbox_to_anchor=(0.02, 0.5), framealpha=0.9)
    fig2.tight_layout()

    out_path_piecewise = (
        out_dir / f"temperature_sanity_piecewise_{args.material}_eps{_eps_tag(args.epsilon)}.png"
    )
    fig2.savefig(out_path_piecewise, dpi=160)
    plt.close(fig2)
    print(f"Wrote {out_path_piecewise}")


if __name__ == "__main__":
    main()
