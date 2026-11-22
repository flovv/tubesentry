# Zero-Upload Browser WASM Auditor (Coming Soon)

> [!NOTE]
> The client-side WebAssembly dropzone (Pyodide + DuckDB-WASM) is currently on the **roadmap** and not yet live.
> Today, you can run 100% local audits immediately via the Python CLI or MCP server:
>
> ```bash
> pip install tubesentry
> tubesentry demo
> tubesentry audit where_ads_showed.csv --lang de,en
> ```

## Planned Browser Workflow
* **Zero Cloud Upload:** Your Google Ads / DV360 CSV will stay inside your browser sandbox with no server storage.
* **Instant Diagnostic:** Drag and drop a *"Where ads showed"* CSV export to review total wasted spend and your Top 25 worst offending channels.
* **Pro Unlock:** Enter a TubeSentry Pro license key (`tube_-...`) to export Google Ads Editor exclusion lists and the interactive HTML audit deck.
