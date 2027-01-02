obs = obslua
local bag, previous = {}, 0
local files = {"Jungla","Castillo","Puerto","Mapa","Taberna","Bosque","Tesoro","Nubes","Armeria","Kualqui","Legendaria"}
local function choose()
  if previous ~= 11 and math.random(100) == 1 then return 11 end
  if #bag == 0 then
    for i=1,10 do bag[i]=i end
    for i=10,2,-1 do
      local j=math.random(i)
      bag[i],bag[j]=bag[j],bag[i]
    end
    if bag[10]==previous then bag[10],bag[1]=bag[1],bag[10] end
  end
  return table.remove(bag)
end
local scene, pending
local function current()
  local src=obs.obs_frontend_get_current_scene()
  if not src then return nil end
  local name=obs.obs_source_get_name(src)
  obs.obs_source_release(src)
  return name
end
local function prepare()
  obs.timer_remove(prepare)
  local expected=pending
  pending=nil
  if not expected or current()~=expected then return end
  local tr=obs.obs_frontend_get_current_transition()
  if not tr then return end
  if obs.obs_source_get_name(tr)=="C98" and string.find(obs.obs_source_get_id(tr),"stinger",1,true) then
    if obs.obs_transition_get_time then
      local t=obs.obs_transition_get_time(tr)
      if t and t>0 and t<1 then
        obs.obs_source_release(tr)
        return
      end
    end
    local settings=obs.obs_source_get_settings(tr)
    local old=obs.obs_data_get_string(settings,"path") or ""
    for i,name in ipairs(files) do
      local tail=name.."_800ms.mov"
      if old:sub(-#tail)==tail then previous=i break end
    end
    local ix=choose()
    local path=script_path()..files[ix].."_800ms.mov"
    if path~=old then
      obs.obs_data_set_string(settings,"path",path)
      obs.obs_source_update(tr,settings)
      previous=ix
      obs.script_log(obs.LOG_INFO,"C98 v2 - Preparada: "..files[ix])
    end
    obs.obs_data_release(settings)
  end
  obs.obs_source_release(tr)
end
local function event(e)
  if e~=obs.OBS_FRONTEND_EVENT_SCENE_CHANGED then return end
  local name=current()
  if not name or name==scene then return end
  scene=name
  pending=name
  obs.timer_remove(prepare)
  obs.timer_add(prepare,2200)
end
function script_description()
  return "C98 v2 | Un solo script activo. Stinger C98, 800 ms. Cambia el archivo tras 2,2 segundos sin cambios de escena. No modifica la escena ni inicia transiciones."
end
function script_load(settings)
  math.randomseed(os.time())
  scene=current()
  obs.obs_frontend_add_event_callback(event)
end
function script_unload()
  pending=nil
  obs.timer_remove(prepare)
  obs.obs_frontend_remove_event_callback(event)
end
