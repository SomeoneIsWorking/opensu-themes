-- Two rows of buildings along the edge of the art, and on every other page the same city far away.

-- The same number for the same seed every time, so the city never changes.
local function chance(seed)
  local v = math.sin(seed * 12.9898) * 43758.5453
  return v - math.floor(v)
end

local function row(d, seed, foot, low, high, colour, opacity, lit)
  local x, each = -10, seed
  while x < d.width do
    each = each + 1
    local wide = 26 + chance(each) * 40
    local tall = low + chance(each + 0.37) * (high - low)
    d:box(x, foot - tall, wide + 1, tall + 1, 0, colour, opacity)
    if chance(each + 0.71) > 0.66 then
      d:line({x + wide / 2, foot - tall, x + wide / 2, foot - tall - 14}, 1.4, colour, opacity)
    end
    if lit > 0 then
      for across = x + 6, x + wide - 8, 8 do
        for up = foot - tall + 7, foot - 8, 10 do
          -- Dark on the left, where the game's facts stand.
          if across > 240 and chance(across * 1.7 + up * 3.1 + each) > 0.72 then
            d:box(across, up, 3.4, 4.6, 0, "#FFD08A", lit)
          end
        end
      end
    end
    x = x + wide
  end
end

return {
  ground = function(d)
    for star = 1, 70 do
      local size = 1 + chance(star + 0.2) * 1.4
      d:box(chance(star) * d.width, chance(star + 0.5) * d.height * 0.6, size, size, size / 2, "ink",
            0.15 + chance(star + 0.9) * 0.4)
    end
    row(d, 300, d.height, d.height * 0.06, d.height * 0.22, "#2B1644", 0.75, 0)
    row(d, 400, d.height, d.height * 0.03, d.height * 0.12, "#160D2C", 0.85, 0)
  end,
  edge = function(d)
    local foot = d.rows + 8
    d:box(0, foot - 150, d.width, 150, 0, "#4A1F55", 0, "#4A1F55", 0.9)
    row(d, 100, foot, 44, 104, "#2B1644", 1, 0.35)
    row(d, 200, foot, 18, 62, "#150F2E", 1, 0.9)
    d:box(0, foot, d.width, d.height - foot, 0, "#150F2E", 1, "#211842", 1)
  end,
}
