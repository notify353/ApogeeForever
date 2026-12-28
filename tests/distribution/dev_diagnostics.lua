-- Exercise the real packaged DEV master with simulated client events and CVars.
local root, mock = assert(arg[1]), dofile(assert(arg[2]))
local master = "ApogeePartyHealthBarsDev"
local originalPrint = print
local function run(opts)
    local W = mock.New()
    local level, writes, log, chat = opts.level or "0", 0, {}, {}
    local secret = W.secret
    ApogeeUIDev, ApogeeDevSettingsRegistry, ApogeeUIDevDB, ApogeeDistributionFamilyLease = nil, nil, nil, nil
    issecretvalue = function(v) return v == secret end
    UnitGUID = function() return "fixture-guid" end
    Enum = {AddOnEnableState={None=0,Some=1,All=2}}
    C_AddOns = {
        GetNumAddOns=function() return opts.prod and 2 or 1 end,
        GetAddOnName=function(i) return i == 1 and master or "ApogeePartyHealthBars" end,
        GetAddOnDependencies=function() end,
        GetAddOnEnableState=function() return 2 end,
        IsAddOnLoaded=function() return false end,
    }
    print = function(text) chat[#chat+1] = text end
    C_Log = { LogMessage=function(text)
        if opts.brokenLog then error("fixture-log-error") end
        log[#log+1] = text
    end }
    C_CVar = {
        GetCVar=function(key)
            assert(key == "taintLog")
            return opts.secret and secret or level
        end,
        GetCVarInfo=function(key)
            assert(key == "taintLog")
            return level, "0", false, false, opts.locked or false, opts.secure or false, opts.readOnly or false
        end,
        SetCVar=function(key, value)
            writes = writes + 1
            assert(key == "taintLog" and value == "1" and not W.combat)
            if opts.denied then error("fixture-denied") end
            if not opts.ignored then level = value end
            return true
        end,
    }
    if opts.missing then C_CVar = nil end
    if opts.failed then Settings.RegisterAddOnCategory = function() error("fixture-failed") end end
    -- Start combat after the mock has positioned the launcher's Settings panel.
    if opts.combat then Settings.RegisterAddOnCategory = function() W.combat = true end end
    local ui = {}
    for line in io.lines(root .. "/" .. master .. "/" .. master .. ".toc") do
        if line:match("%.lua$") then assert(loadfile(root .. "/" .. master .. "/" .. line))(master, ui) end
    end
    W.Event("ADDON_LOADED", master)
    if opts.prod or opts.failed then
        W.Event("PLAYER_LOGIN")
        W.Event("PLAYER_ENTERING_WORLD", true, false)
        assert(writes == 0 and not table.concat(chat):find("taintLog"))
        if opts.prod then assert(#log == 0) else assert(table.concat(log):find("initialization incomplete")) end
        return
    end
    assert(ui.ready)
    if opts.combat then assert(writes == 0) end
    W.Event("ADDON_LOADED", "fixture-unrelated")
    W.Event("ADDON_LOADED", secret)
    W.Event("ADDON_LOADED", "ApogeeHealsDev")
    W.Event("ADDON_LOADED", "ApogeeHealsDev")
    W.Event("ADDON_LOADED", "ApogeeStatsDev")
    W.Event("PLAYER_LOGIN")
    assert(ui.RegisterComponent("stats", {label="Stats"}))
    W.Event("PLAYER_ENTERING_WORLD", not opts.reload, opts.reload or false)
    if opts.combat then
        assert(writes == 0 and #chat == 0)
        W.combat = false
        W.Event("PLAYER_REGEN_ENABLED")
    end
    assert(#chat == 1, "expected a single DEV startup reminder")
    assert(chat[1] == "Apogee DEV: " .. (opts.message or "taintLog enabled (level 1)."), chat[1])
    assert(writes == (opts.writes or 0))
    local count = #log
    level = "0" -- manual changes last for the rest of this UI session
    W.Event("PLAYER_ENTERING_WORLD", false, false)
    W.Event("PLAYER_REGEN_ENABLED")
    W.Event("ADDON_LOADED", "ApogeeEssentialsDev")
    assert(#chat == 1 and #log == count and level == "0")
    W.Event("PLAYER_LOGOUT")
    if not opts.brokenLog then
        local trace = table.concat(log, "\n")
        assert(trace:find("master ready") and trace:find("PLAYER_LOGIN") and trace:find("PLAYER_LOGOUT"))
        assert(trace:find("PLAYER_ENTERING_WORLD " .. (opts.reload and "reload" or "login")))
        assert(trace:find("heals=unregistered") and trace:find("stats=registered"))
        assert(select(2, trace:gsub("ADDON_LOADED heals", "")) == 1)
        assert(not trace:find("fixture"))
    end
end
local off = "taintLog is off. Try /console taintLog 1."
run({writes=1})
run({level="1", reload=true})
run({level="2", message="taintLog enabled (level 2)."})
run({combat=true, writes=1, reload=true})
run({brokenLog=true, writes=1})
for _,key in ipairs({"denied", "ignored"}) do run({[key]=true, writes=1, message=off}) end
for _,key in ipairs({"locked", "secure", "readOnly"}) do run({[key]=true, message=off}) end
for _,key in ipairs({"secret", "missing"}) do run({[key]=true, message="taintLog status unavailable."}) end
run({failed=true})
run({prod=true})
originalPrint("PASS DEV startup diagnostics, chat, CVar safeguards, combat, failure and ownership")
