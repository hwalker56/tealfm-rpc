# Default option is to run build, like a Makefile
param(
    [string]$Task = "build",
    [string]$additional_args = "--standalone"
)

$buildProject = {
    Write-Host "Building teal.rpc..."
    pyside6-project build pyproject.toml

    $argsArray = $additional_args -split " "


    python -m nuitka --show-progress --assume-yes-for-downloads @argsArray teal.rpc.py
}

$cleanBuild = {
    Write-Host "Cleaning..."
    Remove-Item -Recurse -Force teal.rpc.exe, ./teal.rpc.build/, ./teal.rpc.dist/, ./teal.rpc.onefile-build/
}

switch ($Task.ToLower()) {
    "build" {
        & $buildProject
        break
    }
    "clean" {
        & $cleanBuild
        break
    }
    default {
        Write-Host "Unknown task: $Task" -ForegroundColor Red
        Write-Host "Available tasks: build, clean"
        break
    }
}