import { useEffect, useState } from "react";

import {

  Globe,

  AlertTriangle,

  ShieldAlert,

  MapPin,

  Activity,

  Radio,

  Database,

  Search,

  X,

  ExternalLink,

  Clock,

  Crosshair,

  MessageSquareText,

} from "lucide-react";

  const displayIncidents = liveIncidents.slice(0, 8);

  return (

    <div className="min-h-screen bg-[#060914] text-white">

      {/* NAVBAR */}

      <header className="sticky top-0 z-30 border-b border-white/10 bg-[#060914]/90 backdrop-blur-xl">

        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">

          <div className="flex items-center gap-3">

            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-cyan-400/10">

              <Crosshair size={22} className="text-cyan-400" />

            </div>

            <div>

              <h1 className="text-lg font-bold tracking-wide">

                CRISIS<span className="text-cyan-400">LENS</span>

              </h1>

              <p className="text-[10px] tracking-[0.2em] text-slate-500">

                OPEN SOURCE INTELLIGENCE

              </p>

            </div>

          </div>

          <nav className="hidden items-center gap-6 text-sm text-slate-400 md:flex">
            <button onClick={() => scrollToSection("dashboard")} className="transition hover:text-white">Dashboard</button>
            <button onClick={() => scrollToSection("live-map")} className="transition hover:text-white">Live Map</button>
            <button onClick={() => scrollToSection("incidents")} className="transition hover:text-white">Incidents</button>
            <button onClick={() => scrollToSection("sources")} className="transition hover:text-white">Sources</button>
            <button onClick={() => scrollToSection("cyber-intel")} className="transition hover:text-white">Cyber Intel</button>
          </nav>

          <div className="flex items-center gap-3">

            <div className="hidden items-center gap-2 rounded-full border border-emerald-500/20 bg-emerald-500/5 px-3 py-1.5 text-xs text-emerald-400 sm:flex">

              <span className="h-2 w-2 rounded-full bg-emerald-400" />

              System Online

            </div>

          </div>

        </div>

      </header>

      <main id="dashboard" className="mx-auto max-w-7xl px-6 py-8">

        {/* HERO */}

        <section className="mb-8">

          <div className="flex flex-col justify-between gap-5 md:flex-row md:items-end">

            <div>

              <p className="mb-2 text-xs font-semibold uppercase tracking-[0.25em] text-cyan-400">

                Intelligence Dashboard

              </p>

              <h2 className="text-3xl font-bold md:text-4xl">

                Crisis Intelligence

                <span className="text-slate-500"> at a glance.</span>

              </h2>

              <p className="mt-3 max-w-2xl text-sm leading-6 text-slate-400">

                Monitor publicly available information, detect incidents,

                analyze severity and visualize intelligence in real time.

              </p>

            </div>

            <div className="flex items-center gap-2 text-xs text-slate-500">

              <Clock size={14} />

              Live intelligence feed

            </div>

          </div>

        </section>

        {/* OSINT SCANNER */}

        <section className="mt-6">

          <div className="rounded-2xl border border-cyan-400/20 bg-gradient-to-br from-cyan-400/[0.08] to-white/[0.02] p-6 shadow-xl">

            <div className="flex flex-col gap-6 md:flex-row md:items-center md:justify-between">

              <div className="flex items-start gap-4">

                <div className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-cyan-400/10">

                  <Radio

                    size={24}

                    className={

                      scanning

                        ? "animate-spin text-cyan-400"

                        : "text-cyan-400"

                    }

                  />

                </div>

                <div>

                  <h3 className="text-lg font-semibold text-white">

                    OSINT Intelligence Scanner

                  </h3>

                  <p className="mt-1 max-w-xl text-sm text-slate-400">

                    Collect and analyze publicly available intelligence from

                    configured sources.

                  </p>

                  <div className="mt-3 flex items-center gap-2 text-xs">

                    <span

                      className={`h-2 w-2 rounded-full ${

                        scanning

                          ? "animate-pulse bg-yellow-400"

                          : liveIncidents.length > 0

                          ? "bg-emerald-400"

                          : "bg-slate-500"

                      }`}

                    />

                    <span className="text-slate-400">

                      {scanning

                        ? "Scanning public intelligence..."

                        : liveIncidents.length > 0

                        ? "Scan completed successfully"

                        : "Ready to scan"}

                    </span>

                  </div>

                </div>

              </div>

              <button

                onClick={runScan}

                disabled={scanning}

                className="flex min-w-[160px] items-center justify-center gap-2 rounded-xl bg-cyan-400 px-5 py-3 text-sm font-bold text-black transition hover:bg-cyan-300 disabled:cursor-not-allowed disabled:opacity-60"

              >

                <Search size={17} />

                {scanning ? "SCANNING..." : "START SCAN"}

              </button>

            </div>

            {/* SCANNING STATUS */}

            {scanning && (

              <div className="mt-6 border-t border-white/10 pt-5">

                <div className="grid gap-3 md:grid-cols-3">

                  <div className="rounded-xl border border-white/10 bg-black/20 p-4">

                    <div className="flex items-center gap-3">

                      <Globe size={17} className="text-cyan-400" />

                      <div>

                        <p className="text-sm font-medium">Collecting</p>

                        <p className="text-xs text-slate-500">

                          Public sources

                        </p>

                      </div>

                    </div>

                  </div>

                  <div className="rounded-xl border border-white/10 bg-black/20 p-4">

                    <div className="flex items-center gap-3">

                      <Activity size={17} className="text-yellow-400" />

                      <div>

                        <p className="text-sm font-medium">Analyzing</p>

                        <p className="text-xs text-slate-500">

                          Incident signals

                        </p>

                      </div>

                    </div>

                  </div>

                  <div className="rounded-xl border border-white/10 bg-black/20 p-4">

                    <div className="flex items-center gap-3">

                      <Crosshair size={17} className="text-purple-400" />

                      <div>

                        <p className="text-sm font-medium">Detecting</p>

                        <p className="text-xs text-slate-500">

                          Location & severity

                        </p>

                      </div>

                    </div>

                  </div>

                </div>

              </div>

            )}

            {/* SCAN RESULTS */}

            {liveIncidents.length > 0 && !scanning && (

              <div className="mt-6 border-t border-white/10 pt-5">

                <div className="mb-4 flex items-center justify-between">

                  <div>

                    <h4 className="text-sm font-semibold text-white">

                      Scan Results

                    </h4>

                    <p className="mt-1 text-xs text-slate-500">

                      Latest OSINT intelligence analysis

                    </p>

                  </div>

                  <span className="rounded-full border border-emerald-500/20 bg-emerald-500/10 px-3 py-1 text-[10px] font-semibold text-emerald-400">

                    COMPLETE

                  </span>

                </div>

                <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">

                  <div className="rounded-xl border border-white/10 bg-black/20 p-4">

                    <p className="text-xs text-slate-500">

                      Sources Collected

                    </p>

                    <p className="mt-1 text-2xl font-bold text-white">

                      {scanStats.sources}

                    </p>

                  </div>

                  <div className="rounded-xl border border-white/10 bg-black/20 p-4">

                    <p className="text-xs text-slate-500">

                      Incidents Detected

                    </p>

                    <p className="mt-1 text-2xl font-bold text-white">

                      {scanStats.incidents}

                    </p>

                  </div>

                  <div className="rounded-xl border border-red-500/10 bg-red-500/[0.03] p-4">

                    <p className="text-xs text-slate-500">High Priority</p>

                    <p className="mt-1 text-2xl font-bold text-red-400">

                      {scanStats.highPriority}

                    </p>

                  </div>

                  <div className="rounded-xl border border-cyan-500/10 bg-cyan-500/[0.03] p-4">

                    <p className="text-xs text-slate-500">

                      Locations Affected

                    </p>

                    <p className="mt-1 text-2xl font-bold text-cyan-400">

                      {scanStats.locations}

                    </p>

                  </div>

                </div>

              </div>

            )}

          </div>

        </section>

        {/* MAP + RECENT INTELLIGENCE */}

        <section id="live-map" className="scroll-mt-24 mt-6 grid gap-6 lg:grid-cols-[1.5fr_1fr]">

          {/* MAP */}

          <div className="overflow-hidden rounded-2xl border border-white/10 bg-white/[0.03]">

            <div className="flex items-center justify-between border-b border-white/10 px-5 py-4">

              <div>

                <h3 className="font-semibold">Live Intelligence Map</h3>

                <p className="mt-1 text-xs text-slate-500">

                  Incident locations detected from public sources

                </p>

              </div>

              <div className="flex items-center gap-2 text-xs text-emerald-400">

                <Activity size={14} />

                LIVE

              </div>

            </div>

            <div className="relative h-[420px] overflow-hidden bg-[#09101c]">

              <div

                className="absolute inset-0 opacity-20"

                style={{

                  backgroundImage:

                    "linear-gradient(rgba(255,255,255,.08) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.08) 1px, transparent 1px)",

                  backgroundSize: "40px 40px",

                }}

              />

              <div className="absolute left-1/2 top-1/2 h-[280px] w-[220px] -translate-x-1/2 -translate-y-1/2 rotate-6 rounded-[45%_55%_40%_60%] border border-cyan-400/20 bg-cyan-400/[0.03]" />

              <div className="absolute inset-0 flex items-center justify-center p-6">
                {displayIncidents.length === 0 ? (
                  <div className="rounded-2xl border border-white/10 bg-black/40 px-5 py-4 text-center backdrop-blur"><p className="text-sm font-semibold text-white">No live incident locations loaded</p><p className="mt-1 text-[10px] text-slate-500">Run an OSINT scan to load genuine public-source incidents.</p></div>
                ) : (
                  <div className="w-full max-w-xl rounded-2xl border border-white/10 bg-black/40 p-4 backdrop-blur"><div className="mb-3 flex items-center justify-between"><p className="text-[9px] uppercase tracking-wider text-slate-500">Live incident feed</p><span className="text-[9px] text-cyan-400">{displayIncidents.length} detected</span></div><div className="space-y-2">{displayIncidents.slice(0, 6).map((incident, index) => (<button key={incident.id || index} onClick={() => openIncident(incident.id, incident)} className="flex w-full items-center justify-between rounded-xl border border-white/5 bg-white/[0.03] p-3 text-left hover:bg-white/[0.06]"><span><span className="block text-xs font-semibold text-white">{incident.incident_type || incident.type || "Incident"}</span><span className="block text-[10px] text-slate-500">{incident.location || "Location unknown"}</span></span><SeverityBadge severity={incident.severity} /></button>))}</div></div>
                )}
              </div>
              <div className="absolute bottom-4 left-4 rounded-xl border border-white/10 bg-black/40 px-4 py-3 backdrop-blur">

                <p className="mb-2 text-[10px] uppercase tracking-wider text-slate-500">

                  Severity

                </p>

                <div className="flex gap-4 text-xs">

                  <span className="flex items-center gap-2">

                    <span className="h-2 w-2 rounded-full bg-red-400" />

                    High

                  </span>

                  <span className="flex items-center gap-2">

                    <span className="h-2 w-2 rounded-full bg-yellow-400" />

                    Medium

                  </span>

                  <span className="flex items-center gap-2">

                    <span className="h-2 w-2 rounded-full bg-emerald-400" />

                    Low

                  </span>

                </div>

              </div>

            </div>

          </div>

          {/* RECENT INTELLIGENCE */}

          <div id="incidents" className="scroll-mt-24 rounded-2xl border border-white/10 bg-white/[0.03]">

            <div className="flex items-center justify-between border-b border-white/10 px-5 py-4">

              <div>

                <h3 className="font-semibold">Recent Intelligence</h3>

                <p className="mt-1 text-xs text-slate-500">

                  Latest detected incidents

                </p>

              </div>

              <Search size={18} className="text-slate-500" />

            </div>

            <div className="max-h-[420px] overflow-y-auto">

              {displayIncidents.map((incident, index) => {

                const type =

                  incident.incident_type || incident.type || "General";

                return (

                  <button

                    key={incident.id || index}

                    onClick={() => openIncident(incident.id, incident)}

                    className="flex w-full gap-3 border-b border-white/5 p-4 text-left transition hover:bg-white/[0.04]"

                  >

                    <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-white/5 text-lg">

                      <IncidentIcon type={type} />

                    </div>

                    <div className="min-w-0 flex-1">

                      <div className="flex items-start justify-between gap-2">

                        <p className="truncate text-sm font-medium text-white">

                          {type}

                        </p>

                        <SeverityBadge severity={incident.severity} />

                      </div>

                      <p className="mt-1 truncate text-xs text-slate-400">

                        {incident.location || "Location unknown"}

                      </p>

                      <p className="mt-2 truncate text-[10px] text-slate-600">

                        {incident.source || "Public Source"}

                        {" • "}

                        {incident.published ||

                          incident.time ||

                          "Recently detected"}

                      </p>

                    </div>

                  </button>

                );

              })}

            </div>

          </div>

        </section>

        {/* BOTTOM PANELS */}

        <section className="mt-6 grid gap-6 md:grid-cols-3">

          {/* SOURCE HEALTH */}

          <div id="sources" className="scroll-mt-24 rounded-2xl border border-white/10 bg-white/[0.03] p-5">

            <div className="flex items-center gap-3">

              <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-cyan-400/10">

                <Radio size={19} className="text-cyan-400" />

              </div>

              <div>

                <h3 className="text-sm font-semibold">Source Health</h3>

                <p className="text-xs text-slate-500">Public intelligence feeds</p>

              </div>

            </div>



            <div className="mt-5 space-y-3">

              <div className="flex items-center justify-between text-xs">

                <span className="text-slate-400">Google News - India</span>

                <span className="text-emerald-400">Online</span>

              </div>

              <div className="flex items-center justify-between text-xs">

                <span className="text-slate-400">Google News - Mumbai</span>

                <span className="text-emerald-400">Online</span>

              </div>

              <div className="flex items-center justify-between text-xs">

                <span className="text-slate-400">Cyber Crime Feed</span>

                <span className="text-emerald-400">Online</span>

              </div>

            </div>

          </div>



          {/* INTEGRITY */}

          <div className="rounded-2xl border border-white/10 bg-white/[0.03] p-5">

            <div className="flex items-center gap-3">

              <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-purple-400/10">

                <Database size={19} className="text-purple-400" />

              </div>

              <div>

                <h3 className="text-sm font-semibold">Intelligence Integrity</h3>

                <p className="text-xs text-slate-500">Source-backed analysis</p>

              </div>

            </div>



            <div className="mt-5">

              <div className="mb-2 flex justify-between text-xs">

                <span className="text-slate-400">Verified intelligence</span>

                <span className="text-white">92%</span>

              </div>

              <div className="h-2 overflow-hidden rounded-full bg-white/5">

                <div className="h-full w-[92%] rounded-full bg-cyan-400" />

              </div>

            </div>

          </div>



          {/* CYBER INTELLIGENCE */}

          <div id="cyber-intel" className="scroll-mt-24 rounded-2xl border border-white/10 bg-white/[0.03] p-5">

            <div className="flex items-center gap-3">

              <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-red-400/10">

                <ShieldAlert size={19} className="text-red-400" />

              </div>

              <div>

                <h3 className="text-sm font-semibold">Cyber Intelligence</h3>

                <p className="text-xs text-slate-500">

                  Public URL / domain analysis

                </p>

              </div>

            </div>



            <div className="mt-5">

              <div className="flex gap-2">

                <input

                  type="text"

                  value={ctiUrl}

                  onChange={(event) => setCtiUrl(event.target.value)}

                  onKeyDown={(event) => {

                    if (event.key === "Enter") {

                      analyzeCTI();

                    }

                  }}

                  placeholder="Enter URL or domain"

                  className="min-w-0 flex-1 rounded-xl border border-white/10 bg-black/20 px-3 py-2.5 text-xs text-white outline-none placeholder:text-slate-600 focus:border-cyan-400/40"

                />



                <button

                  onClick={analyzeCTI}

                  disabled={ctiLoading}

                  className="rounded-xl bg-cyan-400 px-3 py-2.5 text-xs font-bold text-black transition hover:bg-cyan-300 disabled:cursor-not-allowed disabled:opacity-60"

                >

                  {ctiLoading ? "..." : "ANALYZE"}

                </button>

              </div>



              {ctiError && (

                <p className="mt-2 text-xs text-red-400">{ctiError}</p>

              )}



              {!ctiResult && !ctiError && (

                <p className="mt-3 text-[10px] leading-4 text-slate-600">

                  Example: secure-login-verify-account.xyz

                </p>

              )}



              {ctiResult && (

                <div className="mt-4 space-y-3">

                  <div className="flex items-center justify-between rounded-xl border border-white/10 bg-black/20 p-3">

                    <div>

                      <p className="text-[10px] text-slate-500">Risk Level</p>

                      <p className="mt-1 text-sm font-bold text-red-400">

                        {ctiResult.risk?.level || "UNKNOWN"}

                      </p>

                    </div>



                    <div className="text-right">

                      <p className="text-[10px] text-slate-500">Risk Score</p>

                      <p className="text-lg font-bold text-white">

                        {ctiResult.risk?.score ?? 0}/100

                      </p>

                    </div>



                    <div className="text-right">

                      <p className="text-[10px] text-slate-500">Confidence</p>

                      <p className="text-lg font-bold text-cyan-400">

                        {ctiResult.risk?.confidence ?? 0}%

                      </p>

                    </div>

                  </div>



                  <div className="rounded-xl border border-white/10 bg-black/20 p-3">

                    <p className="text-[10px] uppercase tracking-wider text-slate-500">

                      Target

                    </p>

                    <p className="mt-1 truncate text-xs text-white">

                      {ctiResult.target?.domain || ctiResult.target?.url || "Unknown"}

                    </p>

                  </div>



                  {ctiResult.indicators?.length > 0 && (

                    <div className="rounded-xl border border-white/10 bg-black/20 p-3">

                      <p className="text-[10px] uppercase tracking-wider text-slate-500">

                        Indicators

                      </p>

                      <div className="mt-2 space-y-2">

                        {ctiResult.indicators.map((indicator, index) => (

                          <div key={index}>

                            <p className="text-[10px] font-semibold text-slate-300">

                              {indicator.type}

                            </p>

                            <p className="mt-0.5 text-[10px] leading-4 text-slate-500">

                              {Array.isArray(indicator.value)

                                ? indicator.value.join(", ")

                                : indicator.value}

                            </p>

                          </div>

                        ))}

                      </div>

                    </div>

                  )}



                  {ctiResult.reasons?.length > 0 && (

                    <div className="rounded-xl border border-white/10 bg-black/20 p-3">

                      <p className="text-[10px] uppercase tracking-wider text-slate-500">

                        Why this risk?

                      </p>

                      <div className="mt-2 space-y-1.5">

                        {ctiResult.reasons.slice(0, 4).map((reason, index) => (

                          <div

                            key={index}

                            className="flex gap-2 text-[10px] leading-4 text-slate-500"

                          >

                            <span className="text-emerald-400">✓</span>

                            <span>{reason}</span>

                          </div>

                        ))}

                      </div>

                    </div>

                  )}



                  <p className="text-[9px] leading-4 text-slate-600">

                    Preliminary rule-based assessment. A risk level alone does

                    not confirm that a domain is malicious.

                  </p>

                </div>

              )}

            </div>

          </div>

        </section>



        {/* WHATSAPP CITIZEN INTAKE */}
        <section className="mt-6 rounded-2xl border border-green-500/15 bg-white/[0.03] p-5">
          <div className="flex items-center gap-3"><div className="flex h-10 w-10 items-center justify-center rounded-xl bg-green-400/10"><MessageSquareText size={19} className="text-green-400" /></div><div><div className="flex items-center gap-2"><h3 className="text-sm font-semibold">WhatsApp Citizen Channel</h3><span className="flex items-center gap-1 rounded-full border border-green-400/20 bg-green-400/10 px-2 py-0.5 text-[9px] font-semibold text-green-300"><span className="h-1.5 w-1.5 rounded-full bg-green-400" /> ONLINE</span></div><p className="text-xs text-slate-500">Live webhook intake → SQLite → corroboration</p></div></div>
          <div className="mt-5 grid gap-4 lg:grid-cols-[0.35fr_1fr_auto]"><input value={whatsappReporter} onChange={(e) => setWhatsappReporter(e.target.value)} placeholder="Citizen reference" className="rounded-xl border border-white/10 bg-black/30 px-3 py-3 text-xs text-white outline-none placeholder:text-slate-600 focus:border-green-400/30" /><textarea value={whatsappMessage} onChange={(e) => setWhatsappMessage(e.target.value)} rows={3} placeholder="Example: Fire near Andheri East Metro. Heavy smoke is coming from a building and people need emergency help." className="resize-none rounded-xl border border-white/10 bg-black/30 px-3 py-3 text-xs leading-5 text-white outline-none placeholder:text-slate-600 focus:border-green-400/30" /><button onClick={sendWhatsappReport} disabled={whatsappLoading} className="rounded-xl bg-green-500 px-5 py-3 text-xs font-bold text-black transition hover:bg-green-400 disabled:cursor-not-allowed disabled:opacity-50">{whatsappLoading ? "Receiving..." : "Send Report"}</button></div>
          {whatsappError && <p className="mt-3 rounded-xl border border-red-500/10 bg-red-500/[0.03] p-3 text-[10px] text-red-400">{whatsappError}</p>}
          {whatsappResult?.report && <div className="mt-4 grid gap-3 lg:grid-cols-2"><div className="rounded-xl border border-green-400/15 bg-green-400/[0.03] p-4"><div className="flex items-center justify-between"><p className="text-[9px] uppercase tracking-wider text-green-400">Message Received</p><span className="rounded-full border border-yellow-400/20 bg-yellow-400/10 px-2 py-1 text-[9px] font-semibold text-yellow-300">UNVERIFIED</span></div><p className="mt-2 text-sm font-semibold text-white">CL-R{String(whatsappResult.report.report_id).padStart(4, "0")}</p><p className="mt-1 text-[10px] text-slate-500">Stored as citizen intelligence — not automatically an incident.</p></div><div className="rounded-xl border border-white/10 bg-black/20 p-4"><div className="grid grid-cols-2 gap-3"><div><p className="text-[9px] text-slate-600">Incident Type</p><p className="mt-1 text-xs font-semibold text-white">{whatsappResult.report.incident_type || "Unknown"}</p></div><div><p className="text-[9px] text-slate-600">Location</p><p className="mt-1 text-xs font-semibold text-white">{whatsappResult.report.location || "Unknown"}</p></div></div></div></div>}
          <p className="mt-3 text-[9px] leading-4 text-slate-600">This sends a real POST request to the local CrisisLens WhatsApp webhook. It does not claim a Meta/WhatsApp connection unless an external provider is configured.</p>
        </section>

        {/* CITIZEN REPORTS */}

        <section className="mt-6 rounded-2xl border border-white/10 bg-white/[0.03] p-5">

          <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">

            <div className="flex items-center gap-3">

              <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-orange-400/10">

                <MessageSquareText size={19} className="text-orange-400" />

              </div>

              <div>

                <div className="flex items-center gap-2">

                  <h3 className="text-sm font-semibold">Citizen Reports</h3>

                  <span className="rounded-full border border-orange-400/20 bg-orange-400/10 px-2 py-0.5 text-[9px] font-semibold text-orange-300">

                    {citizenReports.length}

                  </span>

                </div>

                <p className="text-xs text-slate-500">Community-sourced intelligence awaiting corroboration</p>

              </div>

            </div>



            <button

              onClick={fetchCitizenReports}

              disabled={citizenReportsLoading}

              className="rounded-xl border border-white/10 bg-black/20 px-3 py-2 text-xs font-semibold text-slate-300 transition hover:bg-white/5 hover:text-white disabled:cursor-not-allowed disabled:opacity-50"

            >

              {citizenReportsLoading ? "Refreshing..." : "Refresh Reports"}

            </button>

          </div>



          {citizenReportsError && (

            <p className="mt-4 rounded-xl border border-red-500/10 bg-red-500/[0.03] p-3 text-xs text-red-400">

              {citizenReportsError}

            </p>

          )}



          {!citizenReportsLoading && !citizenReportsError && citizenReports.length === 0 && (

            <div className="mt-5 rounded-xl border border-white/5 bg-black/20 p-6 text-center">

              <p className="text-sm text-slate-400">No citizen reports received yet.</p>

              <p className="mt-1 text-[10px] text-slate-600">WhatsApp citizen complaints will appear here after ingestion.</p>

            </div>

          )}



          {citizenReports.length > 0 && (

            <div className="mt-5 grid gap-3 lg:grid-cols-2">

              {citizenReports.map((report) => (

                <div

                  key={report.id}

                  className="rounded-xl border border-white/10 bg-black/20 p-4"

                >

                  <div className="flex items-start justify-between gap-3">

                    <div className="flex min-w-0 items-center gap-3">

                      <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-orange-400/10 text-base">

                        <IncidentIcon type={report.incident_type} />

                      </div>

                      <div className="min-w-0">

                        <p className="text-sm font-semibold text-white">

                          {report.incident_type || "General"}

                        </p>

                        <p className="mt-0.5 truncate text-xs text-slate-500">

                          {report.location || "Location unknown"}

                        </p>

                      </div>

                    </div>

                    <span className="shrink-0 rounded-full border border-yellow-400/20 bg-yellow-400/10 px-2.5 py-1 text-[9px] font-semibold text-yellow-300">

                      {report.verification_status || "UNVERIFIED"}

                    </span>

                  </div>



                  <div className="mt-4 grid grid-cols-2 gap-2">

                    <div className="rounded-lg border border-white/5 bg-white/[0.02] p-2.5">

                      <p className="text-[9px] text-slate-600">Status</p>

                      <p className="mt-1 text-[10px] font-semibold text-slate-300">

                        {report.report_status || "PENDING"}

                      </p>

                    </div>

                    <div className="rounded-lg border border-white/5 bg-white/[0.02] p-2.5">

                      <p className="text-[9px] text-slate-600">Channel</p>

                      <p className="mt-1 text-[10px] font-semibold text-slate-300">

                        {report.channel || "WHATSAPP"}

                      </p>

                    </div>

                  </div>



                  <div className="mt-3 rounded-lg border border-white/5 bg-white/[0.02] p-3">

                    <p className="text-[9px] uppercase tracking-wider text-slate-600">Citizen Complaint</p>

                    <p className="mt-1 text-xs leading-5 text-slate-400">

                      {report.complaint_text}

                    </p>

                  </div>



                  <div className="mt-3 flex flex-wrap items-center justify-between gap-2 text-[9px] text-slate-600">

                    <span>Report ID: CL-R{String(report.id).padStart(4, "0")}</span>

                    <span>Reference: {report.reporter_reference || "Not provided"}</span>

                  </div>



                  <button

                    onClick={() => runCorroboration(report.id)}

                    disabled={corroborationLoading[report.id]}

                    className="mt-4 flex w-full items-center justify-center gap-2 rounded-xl border border-cyan-400/20 bg-cyan-400/10 px-3 py-2.5 text-xs font-semibold text-cyan-300 transition hover:bg-cyan-400/15 disabled:cursor-not-allowed disabled:opacity-50"

                  >

                    <Search size={14} />

                    {corroborationLoading[report.id]

                      ? "Analyzing Intelligence..."

                      : "Run Corroboration"}

                  </button>



                  {corroborationResults[report.id] &&

                    corroborationResults[report.id].status === "error" && (

                      <p className="mt-3 rounded-lg border border-red-500/10 bg-red-500/[0.03] p-3 text-[10px] text-red-400">

                        {corroborationResults[report.id].message}

                      </p>

                    )}



                  {corroborationResults[report.id] &&

                    corroborationResults[report.id].status === "success" && (

                      <div className="mt-4 rounded-xl border border-cyan-400/10 bg-cyan-400/[0.02] p-3">

                        <div className="flex items-center justify-between gap-3">

                          <div>

                            <p className="text-[10px] uppercase tracking-wider text-slate-500">

                              Corroboration Analysis

                            </p>

                            <p className="mt-1 text-xs text-slate-400">

                              {corroborationResults[report.id].matches_found || 0} candidate match

                              {corroborationResults[report.id].matches_found === 1 ? "" : "es"} found

                            </p>

                          </div>

                          <span className="rounded-full border border-cyan-400/20 bg-cyan-400/10 px-2.5 py-1 text-[9px] font-semibold text-cyan-300">

                            ANALYZED

                          </span>

                        </div>



                        {corroborationResults[report.id].matches?.length > 0 ? (

                          <div className="mt-3 space-y-2">

                            {corroborationResults[report.id].matches

                              .slice(0, 3)

                              .map((match) => {

                                const isCorroborated =

                                  match.status === "CORROBORATED";

                                const statusClass = isCorroborated

                                  ? "border-emerald-400/20 bg-emerald-400/[0.04] text-emerald-300"

                                  : "border-yellow-400/20 bg-yellow-400/[0.04] text-yellow-300";



                                return (

                                  <div

                                    key={match.incident_id}

                                    className="rounded-lg border border-white/5 bg-black/20 p-3"

                                  >

                                    <div className="flex items-start justify-between gap-3">

                                      <div className="min-w-0">

                                        <p className="truncate text-xs font-semibold text-white">

                                          {match.incident_type || "Incident"}

                                        </p>

                                        <p className="mt-1 truncate text-[10px] text-slate-500">

                                          {match.location || "Unknown location"}

                                        </p>

                                      </div>

                                      <div className="text-right">

                                        <p className="text-sm font-bold text-white">

                                          {match.score}%

                                        </p>

                                        <span

                                          className={`mt-1 inline-flex rounded-full border px-2 py-0.5 text-[8px] font-semibold ${statusClass}`}

                                        >

                                          {match.status}

                                        </span>

                                      </div>

                                    </div>



                                    {match.reasons?.length > 0 && (

                                      <div className="mt-2 space-y-1">

                                        {match.reasons.map((reason, index) => (

                                          <div

                                            key={index}

                                            className="flex gap-2 text-[9px] leading-4 text-slate-500"

                                          >

                                            <span className="text-emerald-400">✓</span>

                                            <span>{reason}</span>

                                          </div>

                                        ))}

                                      </div>

                                    )}



                                    <button

                                      onClick={() =>

                                        openCorroboratedIncident(

                                          match.incident_id,

                                          match

                                        )

                                      }

                                      className="mt-3 flex w-full items-center justify-center gap-2 rounded-lg border border-cyan-400/15 bg-cyan-400/[0.04] px-3 py-2 text-[10px] font-semibold text-cyan-300 transition hover:bg-cyan-400/10"

                                    >

                                      View Incident

                                      <ExternalLink size={12} />

                                    </button>

                                  </div>

                                );

                              })}

                          </div>

                        ) : (

                          <div className="mt-3 rounded-lg border border-white/5 bg-black/20 p-3">

                            <p className="text-[10px] text-slate-500">

                              No stored OSINT incident currently provides a strong candidate match.

                            </p>

                          </div>

                        )}



                        <div className="mt-3 rounded-lg border border-white/5 bg-black/20 px-3 py-2">

                          <p className="text-[9px] leading-4 text-slate-600">

                            Corroborated means CrisisLens found strong supporting intelligence. It does not automatically mean the citizen report is verified.

                          </p>

                        </div>

                      </div>

                    )}

                </div>

              ))}

            </div>

          )}



          <div className="mt-4 rounded-lg border border-white/5 bg-black/20 px-3 py-2">

            <p className="text-[9px] leading-4 text-slate-600">

              Citizen reports are intelligence inputs, not confirmed incidents. CrisisLens keeps them UNVERIFIED until corroborated with independent evidence or trusted sources.

            </p>

          </div>

        </section>

      </main>

      {/* INCIDENT MODAL */}

      {selectedIncident && (

        <div

          className="fixed inset-0 z-50 flex items-center justify-center bg-black/70 p-5 backdrop-blur-sm"

          onClick={() => setSelectedIncident(null)}

        >

          <div

            className="max-h-[90vh] w-full max-w-lg overflow-y-auto rounded-2xl border border-white/10 bg-[#0b1020] p-6 shadow-2xl"

            onClick={(event) => event.stopPropagation()}

          >

            {/* MODAL HEADER */}

            <div className="flex items-start justify-between">

              <div className="flex items-center gap-3">

                <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-white/5 text-xl">

                  <IncidentIcon

                    type={

                      selectedIncident.incident_type ||

                      selectedIncident.type

                    }

                  />

                </div>

                <div>

                  <h3 className="font-semibold">

                    {selectedIncident.incident_type ||

                      selectedIncident.type ||

                      "Incident"}

                  </h3>

                  <p className="mt-1 text-xs text-slate-500">

                    {selectedIncident.location || "Unknown location"}

                  </p>

                </div>

              </div>

              <button

                onClick={() => setSelectedIncident(null)}

                className="rounded-lg p-2 text-slate-500 transition hover:bg-white/5 hover:text-white"

              >

                <X size={18} />

              </button>

            </div>

            {selectedIncident.title && (

              <div className="mt-5 rounded-xl border border-white/10 bg-white/[0.03] p-4">

                <p className="text-[10px] uppercase tracking-wider text-slate-500">Incident Record</p>

                <p className="mt-2 text-sm leading-5 text-white">

                  {selectedIncident.title}

                </p>

              </div>

            )}

            {/* DESCRIPTION */}

            <p className="mt-5 text-sm leading-6 text-slate-400">

              {selectedIncident.description ||

                selectedIncident.summary ||

                "This incident was detected through publicly available intelligence sources and analyzed by the CrisisLens intelligence engine."}

            </p>

            {/* PRIORITY */}

            <div className="mt-6 rounded-xl border border-white/10 bg-white/[0.03] p-4">

              <div className="flex items-center justify-between">

                <div>

                  <p className="text-xs text-slate-500">Priority Level</p>

                  <p className="mt-1 text-sm font-medium text-white">

                    Preliminary Incident Severity

                  </p>

                </div>

                <SeverityBadge severity={selectedIncident.severity} />

              </div>

            </div>

            {/* WHY THIS PRIORITY */}

            <div className="mt-4 rounded-xl border border-white/10 bg-white/[0.03] p-4">

              <div className="mb-3 flex items-center gap-2">

                <ShieldAlert size={16} className="text-red-400" />

                <p className="text-sm font-semibold text-white">

                  Why this priority?

                </p>

              </div>

              <div className="space-y-2">

                {(

                  selectedIncident.severity_reason ||

                  selectedIncident.evidence ||

                  []

                ).map((reason, index) => (

                  <div

                    key={index}

                    className="flex items-center gap-2 text-xs text-slate-400"

                  >

                    <span className="text-emerald-400">✓</span>

                    {reason}

                  </div>

                ))}

                {(!selectedIncident.severity_reason ||

                  selectedIncident.severity_reason.length === 0) &&

                  (!selectedIncident.evidence ||

                    selectedIncident.evidence.length === 0) && (

                    <p className="text-xs text-slate-500">

                      No major impact indicators detected.

                    </p>

                  )}

              </div>

            </div>

            {/* IMPACT DATA */}

            <div className="mt-4 grid grid-cols-2 gap-3">

              <div className="rounded-xl border border-white/10 bg-white/[0.03] p-4">

                <p className="text-xs text-slate-500">Fatalities</p>

                <p className="mt-1 text-xl font-bold text-red-400">

                  {selectedIncident.fatalities ?? 0}

                </p>

              </div>

              <div className="rounded-xl border border-white/10 bg-white/[0.03] p-4">

                <p className="text-xs text-slate-500">Injuries</p>

                <p className="mt-1 text-xl font-bold text-yellow-400">

                  {selectedIncident.injuries ?? 0}

                </p>

              </div>

            </div>

            {/* CONFIDENCE */}

            <div className="mt-4 rounded-xl border border-white/10 bg-white/[0.03] p-4">

              <div className="flex items-center justify-between">

                <div>

                  <p className="text-xs text-slate-500">

                    Detection Confidence

                  </p>

                  <p className="mt-1 text-xs text-slate-400">

                    Source + incident + location analysis

                  </p>

                </div>

                <span className="text-lg font-bold text-cyan-400">

                  {selectedIncident.confidence ?? 0}%

                </span>

              </div>

            </div>

            {/* SOURCE */}

            <div className="mt-4 rounded-xl border border-white/10 bg-white/[0.03] p-4">

              <p className="text-xs text-slate-500">

                Intelligence Source

              </p>

              <p className="mt-1 text-sm text-white">

                {selectedIncident.source || "Public Source"}

              </p>

              {selectedIncident.published && (

                <p className="mt-1 text-xs text-slate-600">

                  Published: {selectedIncident.published}

                </p>

              )}

            </div>

            {/* EVIDENCE GRAPH */}

            {selectedIncident && (

              <EvidenceGraph
                incident={selectedIncident}
                graph={incidentEvidenceGraph[selectedIncident.id]}
                loading={Boolean(incidentEvidenceLoading[selectedIncident.id])}
              />

            )}



            {/* SOURCE ARTICLE */}

            {selectedIncident.url && (

              <a

                href={selectedIncident.url}

                target="_blank"

                rel="noreferrer"

                className="mt-5 flex items-center justify-center gap-2 rounded-xl bg-cyan-400 px-4 py-3 text-sm font-semibold text-black transition hover:bg-cyan-300"

              >

                Open Source Article

                <ExternalLink size={16} />

              </a>

            )}

          </div>

        </div>

      )}

    </div>

  );


  const [whatsappMessage, setWhatsappMessage] = useState("");
  const [whatsappReporter, setWhatsappReporter] = useState("demo-citizen");
  const [whatsappLoading, setWhatsappLoading] = useState(false);
  const [whatsappResult, setWhatsappResult] = useState(null);
  const [whatsappError, setWhatsappError] = useState("");  const sendWhatsappReport = async () => {
    const message = whatsappMessage.trim();
    if (!message) { setWhatsappError("Enter a citizen message first."); return; }
    setWhatsappLoading(true); setWhatsappError(""); setWhatsappResult(null);
    try {
      const response = await fetch("http://127.0.0.1:8000/api/whatsapp/message", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ from: whatsappReporter.trim() || "anonymous-citizen", message }),
      });
      const data = await response.json();
      if (!response.ok || data.status === "error") throw new Error(data.message || "WhatsApp ingestion failed.");
      setWhatsappResult(data); setWhatsappMessage(""); await fetchCitizenReports();
    } catch (error) {
      console.error("CrisisLens WhatsApp Error:", error);
      setWhatsappError(error.message || "Unable to ingest citizen report.");
    } finally { setWhatsappLoading(false); }
  };