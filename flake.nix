{
  description = "Develop Python on Nix with uv";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs/nixos-unstable";
  };

  outputs =
    { nixpkgs, ... }:
    let
      inherit (nixpkgs) lib;
      forAllSystems = lib.genAttrs lib.systems.flakeExposed;
    in
    {
      devShells = forAllSystems (
        system:
        let
          pkgs = nixpkgs.legacyPackages.${system};
        in
        {
          default = pkgs.mkShell {
            packages = [
              pkgs.python3
              pkgs.uv
              pkgs.cmake
              pkgs.pkg-config
              pkgs.python3Packages.pybind11
              pkgs.gcc
            ];

            shellHook = ''
              unset PYTHONPATH
              export CMAKE_PREFIX_PATH="${pkgs.python3Packages.pybind11}/share/cmake/pybind11:$CMAKE_PREFIX_PATH"
              uv sync # Ensure uv environment exists and has the right packages
              source .venv/bin/activate
            '';
          };
        }
      );
    };
}
