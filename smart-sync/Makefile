# HCA Smart-Sync - Development Makefile
# Convenience commands for smart-sync development

.PHONY: help install test test-cov diff-cover lint format clean dev cli status build package

help: ## Show this help message
	@echo "HCA Smart-Sync - Development Commands"
	@echo "===================================="
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

# Installation commands
install: ## Install dependencies
	@echo "📦 Installing smart-sync..."
	uv sync --no-dev
	@echo "✅ Installation completed"

dev: ## Set up for development (with dev dependencies)
	@echo "🛠️  Setting up for development..."
	uv sync
	@echo "✅ Development setup complete"

# Testing commands
test-all: ## Run tests
	@echo "🧪 Running tests..."
	uv run pytest
	@echo "✅ Tests completed"

test-cov: ## Run tests with coverage (fails below the floor in pyproject.toml)
	@echo "🧪 Running tests with coverage..."
	uv run pytest --cov --cov-report=term --cov-report=xml
	@echo "✅ Tests with coverage completed"

# The branch that diff-cover compares with. CI passes the pull request's base branch.
BASE ?= main

diff-cover: ## Check coverage of changed lines (needs Python 3.11+; run test-cov first, and `git add` new files; BASE=<branch>, default main)
	@echo "🧪 Checking coverage of the lines changed since origin/$(BASE)..."
	uv run diff-cover coverage.xml --compare-branch origin/$(BASE) --fail-under 80 --format markdown:diff-cover.md
	@echo "✅ Changed-line coverage check completed"

# Code quality commands
lint: ## Run linting
	@echo "🔍 Running linting..."
	uv run ruff check src tests
	uv run mypy src
	@echo "✅ Linting completed"

format: ## Format code
	@echo "🎨 Formatting code..."
	uv run ruff check --fix src tests
	@echo "✅ Formatting completed"

# Cleanup commands
clean: ## Clean build artifacts
	@echo "🧹 Cleaning build artifacts..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
	rm -rf .coverage coverage.xml diff-cover.md htmlcov/
	rm -rf dist/ build/
	@echo "✅ Cleanup completed"

# Build commands
build: ## Build wheel and source distribution
	@echo "🔨 Building distribution packages..."
	uv build
	@echo "✅ Build completed - artifacts in dist/"
	@ls -la dist/

package: clean build ## Clean and build fresh distribution packages
	@echo "📦 Fresh package build completed"

# CLI commands
cli: ## Run smart-sync CLI (pass args with ARGS="...")
	uv run hca-smart-sync $(ARGS)

# Status commands
status: ## Show project status
	@echo "📊 Smart-Sync Status"
	@echo "==================="
	@echo ""
	@echo "Dependencies: $$(uv export --frozen --no-hashes --no-header --no-emit-project -q | grep -c "==") packages"
	@echo "Tests: $$(find tests -name '*.py' | wc -l | tr -d ' ') test files"
	@echo "Source: $$(find src -name '*.py' | wc -l | tr -d ' ') Python files"
	@echo ""
