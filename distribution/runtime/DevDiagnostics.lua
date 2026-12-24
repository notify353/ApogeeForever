-- Bundled after the admitted Forever DEV launcher. No saved state or gameplay hooks.
do
    local master, ui = ...
    local function ownsUI()
        return master == "ApogeePartyHealthBarsDev" and ui == ApogeeUIDev
            and ui.__ApogeeFamilyAdmission(master) == true
    end

    local function log(message)
        if type(C_Log) == "table" and type(C_Log.LogMessage) == "function" then
            pcall(C_Log.LogMessage, "Apogee DEV: " .. message)
        end
    end

    local function level()
        if type(C_CVar) ~= "table" or type(C_CVar.GetCVar) ~= "function" then return end
        local ok, value = pcall(C_CVar.GetCVar, "taintLog")
        if ok and not issecretvalue(value) and type(value) == "string" and value:match("^%d+$") then
            return tonumber(value)
        end
    end

    local function enable(frame)
        if level() ~= 0 then return end
        if InCombatLockdown() then
            frame:RegisterEvent("PLAYER_REGEN_ENABLED")
            return true
        end
        if type(C_CVar.GetCVarInfo) ~= "function" or type(C_CVar.SetCVar) ~= "function" then return end
        local ok, value, _, _, _, locked, secure, readOnly = pcall(C_CVar.GetCVarInfo, "taintLog")
        if ok and not issecretvalue(value) and value == "0"
            and not issecretvalue(locked) and locked == false
            and not issecretvalue(secure) and secure == false
            and not issecretvalue(readOnly) and readOnly == false then
            pcall(C_CVar.SetCVar, "taintLog", "1")
        end
    end

    local function remind()
        -- Always report the readback, even if the setter returned success.
        local current = level()
        local message = "taintLog status unavailable."
        if current == 0 then
            message = "taintLog is off. Try /console taintLog 1."
        elseif current then
            message = "taintLog enabled (level " .. current .. ")."
        end
        log(message)
        if type(print) == "function" then pcall(print, "Apogee DEV: " .. message) end
    end

    local function start()
        if not ownsUI() then return end
        local frame = CreateFrame("Frame")
        local children = {
            ApogeeHealsDev = "heals", ApogeeKeybindsDev = "keybinds",
            ApogeeGroupAlertDev = "dungeons", ApogeeEssentialsDev = "essentials",
            ApogeeStatsDev = "stats",
        }
        local loaded, ready, waiting, announced = {}, false, false, false
        local function onEvent(_, event, arg1, arg2)
            if event == "ADDON_LOADED" then
                if issecretvalue(arg1) or type(arg1) ~= "string" then return end
                if arg1 == master and not ready then
                    if not ownsUI() or ui.failed or not ui.ready then
                        frame:UnregisterAllEvents()
                        log("master initialization incomplete")
                        return
                    end
                    ready = true
                    log("master ready")
                    waiting = enable(frame)
                elseif ready and children[arg1] and not loaded[arg1] then
                    loaded[arg1] = true
                    log("ADDON_LOADED " .. children[arg1])
                end
                return
            end
            frame:UnregisterEvent(event)
            if not ready or not ownsUI() or ui.failed then
                frame:UnregisterAllEvents()
                return
            end
            if event == "PLAYER_LOGOUT" then
                log(event)
                frame:UnregisterAllEvents()
                return
            elseif event == "PLAYER_LOGIN" then
                log(event)
            elseif event == "PLAYER_REGEN_ENABLED" then
                waiting = enable(frame)
            elseif event == "PLAYER_ENTERING_WORLD" then
                frame:UnregisterEvent("ADDON_LOADED")
                local reason = "entry"
                if not issecretvalue(arg2) and arg2 == true then reason = "reload"
                elseif not issecretvalue(arg1) and arg1 == true then reason = "login" end
                local status = {}
                for addon, id in pairs(children) do
                    local state = ui.components[id] and "registered" or (loaded[addon] and "unregistered" or "unseen")
                    status[#status + 1] = id .. "=" .. state
                end
                table.sort(status)
                log(event .. " " .. reason .. " " .. table.concat(status, " "))
            end
            if not waiting and not announced then
                announced = true
                remind()
            end
        end
        frame:SetScript("OnEvent", function(...)
            if not pcall(onEvent, ...) then
                frame:UnregisterAllEvents()
                log("startup diagnostics unavailable")
            end
        end)
        for _, event in ipairs({"ADDON_LOADED", "PLAYER_LOGIN", "PLAYER_ENTERING_WORLD", "PLAYER_LOGOUT"}) do
            frame:RegisterEvent(event)
        end
        log("launcher loaded")
    end
    pcall(start)
end
