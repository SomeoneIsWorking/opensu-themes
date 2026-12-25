-- Hills of cut paper, the far ones pale and the near ones deep, each with a shadow on the sheet behind it:
-- under a low sun, and on the dark side under the moon.

local hills = {
  {at = 0.56, tall = 0.085, wide = 1.15, shift = 0.4, day = "#F9CB9C", night = "#443B78"},
  {at = 0.67, tall = 0.075, wide = 0.85, shift = 2.1, day = "#F4B183", night = "#393267"},
  {at = 0.79, tall = 0.060, wide = 0.95, shift = 4.0, day = "#EE9C7C", night = "#2D2955"},
  {at = 0.90, tall = 0.040, wide = 0.70, shift = 5.2, day = "#A9C3A0", night = "#1D3A46"},
}
local step = 8

local function top(hill, x, d)
  local t = x / d.height / hill.wide
  local wave = math.sin(t * 3.1 + hill.shift) + 0.35 * math.sin(t * 7.3 + hill.shift * 2)
  return (hill.at - hill.tall * wave) * d.height
end

local function sun(d)
  local x, y, r = d.width * 0.76, d.height * 0.42, d.height * 0.19
  for ring = 3, 0, -1 do
    local far = r + ring * d.height * 0.05
    d:box(x - far, y - far, far * 2, far * 2, far, "#FFF3D6",
          ring == 0 and 0.95 or d.dark and 0.07 or 0.28)
  end
end

return {
  ground = function(d)
    sun(d)
    local shadow = d.dark and "#0A0820" or "#33203F"
    for _, hill in ipairs(hills) do
      local ridge = {}
      for x = -step, d.width + step, step do
        ridge[#ridge + 1] = x
        ridge[#ridge + 1] = top(hill, x, d)
      end
      -- The shadow is a few lines over each other, the widest the faintest.
      for width = 14, 2, -4 do
        d:line(ridge, width, shadow, 0.05)
      end
      for each = 1, #ridge - 3, 2 do
        -- One dp over the next strip, so no seam shows between them.
        d:fill({ridge[each], ridge[each + 1], ridge[each + 2] + 1, ridge[each + 3],
                ridge[each + 2] + 1, d.height, ridge[each], d.height}, d.dark and hill.night or hill.day, 1)
      end
    end
  end,
}
