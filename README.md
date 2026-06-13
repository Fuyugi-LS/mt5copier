<div align="center">
  <img src="logo.png" alt="MT5 Copier Logo" width="200" height="200" style="max-width: 100%;">
  <br><br>

  <img src="https://img.shields.io/badge/license-Public%20Domain-blue.svg" alt="License">
  <img src="https://img.shields.io/badge/python-3.8%2B-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/platform-Windows-lightgrey.svg" alt="Platform">
  <img src="https://img.shields.io/badge/data--engine-PyArrow-orange.svg" alt="Data Engine">

  <h1>MT5 Copier</h1>
  <p><strong>Historical Data Extraction Utility for MetaTrader 5</strong></p>
</div>

<hr />

<p>A robust Python utility to extract 15 years (2011–2026) of historical M15, H1, and D1 price data from MetaTrader 5. Designed for quantitative analysis and backtesting, this script ensures 100% data fidelity by preserving the broker's native timezone and saving the output as highly compressed, bit-perfect Parquet files.</p>

<h2>Features</h2>
<ul>
  <li><strong>Secure Authentication:</strong> Uses a <code>.env</code> file to keep your broker credentials and terminal paths out of source control.</li>
  <li><strong>Bypass History Limits:</strong> Implements a sliding window extraction method (1-year chunks) to circumvent MT5 server export caps.</li>
  <li><strong>Zero Rectification:</strong> Maintains the exact epoch timestamps provided by the broker. No unwanted UTC conversions or timezone shifts are applied.</li>
  <li><strong>Data Integrity Verification:</strong> Automatically reloads the generated <code>.parquet</code> files and performs a strict assertion test against the raw arrays to guarantee zero data loss during disk write.</li>
  <li><strong>PyArrow Backend:</strong> Uses the <code>pyarrow</code> engine for lightning-fast columnar storage and schema preservation.</li>
</ul>

<h2>Prerequisites</h2>
<ul>
  <li><strong>OS:</strong> Windows (The <code>MetaTrader5</code> Python package is built strictly for Windows).</li>
  <li><strong>MetaTrader 5:</strong> Installed and logged into your broker.</li>
  <li><strong>Chart Settings:</strong> In MT5, go to <em>Tools &gt; Options &gt; Charts</em> and set "Max bars in chart" to <code>Unlimited</code>.</li>
</ul>

<h2>Installation</h2>
<ol>
  <li>Clone the repository.</li>
  <li>Install the required dependencies:</li>
</ol>
<pre><code>pip install -r requirements.txt</code></pre>

<h2>Configuration</h2>
<p>Create a file named <code>.env</code> in the root directory of the project and populate it with your specific MT5 credentials:</p>

<pre><code>login=12345678
password=YourSecretPassword
server=YourBroker-ServerName
terminal=C:\Program Files\MetaTrader 5\terminal64.exe</code></pre>

<p><em>Note: Ensure the <code>login</code> value is strictly numeric and the <code>terminal</code> path points directly to your <code>terminal64.exe</code> executable.</em></p>

<h2>Usage</h2>
<p>Run the script to begin the extraction process:</p>
<pre><code>python load_data.py</code></pre>

<h3>Expected Output</h3>
<p>The script will generate three <code>.parquet</code> files in the working directory (timestamped to the date of execution):</p>
<ul>
  <li><code>XAUUSD_M15_15Y_2026_06_14T00_00_00+03.parquet</code></li>
  <li><code>XAUUSD_H1_15Y_2026_06_14T00_00_00+03.parquet</code></li>
  <li><code>XAUUSD_D1_15Y_2026_06_14T00_00_00+03.parquet</code></li>
</ul>

<h2>License</h2>
<p><strong>Public Domain</strong></p>
<p>This software is free and unencumbered public domain software. Anyone is free to copy, modify, publish, use, compile, sell, or distribute this software, either in source code form or as a compiled binary, for any purpose, commercial or non-commercial, and by any means without any restriction.</p>
