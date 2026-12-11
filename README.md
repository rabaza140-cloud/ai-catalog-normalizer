# AI Product Catalog Normalizer & SEO Generator

An open-source utility designed to clean messy e-commerce product spreadsheets, standardize attributes (sizes, colors, categories), and automatically generate SEO-friendly product descriptions and meta tags using LLMs.

## Features
- **Attribute Standardization:** Normalizes inconsistent product variants (e.g., mapping `XL`, `X-Large`, and `Extra Large` into a unified schema).
- **Automated SEO Metadata:** Generates structured product titles, meta descriptions, and search tags from raw supplier notes.
- **CSV / JSON Validation:** Ensures clean data formatting before importing products into Shopify, WooCommerce, or custom storefronts.
- **Batch Processing Prompts:** Optimized prompt templates for processing large product catalogs with low token overhead.

## Repository Structure
- `prompts/catalog_cleaner.md` — Prompt instructions for attribute extraction and normalization.
- `schemas/product_output.json` — Target JSON schema for clean, storefront-ready product entries.
- `scripts/validate_catalog.py` — Lightweight Python validation script to check required fields and data types.

## Quick Start
1. Clone the repository:
   ```bash
   git clone [https://github.com/rabaza140-cloud/ai-catalog-normalizer.git](https://github.com/YOUR_USERNAME/ai-catalog-normalizer.git)
