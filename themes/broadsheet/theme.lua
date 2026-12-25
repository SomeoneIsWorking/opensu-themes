-- A page of newsprint: a double rule under the head, columns, and halftone in one corner.

local side = 18

local function double(d, y, thick, thin)
  d:line({side, y, d.width - side, y}, thick, "ink", 0.9)
  d:line({side, y + thick + 2, d.width - side, y + thick + 2}, thin, "ink", 0.9)
end

return {
  ground = function(d)
    -- Between the top bar and the name of the first row of covers.
    local head = d.rows > 30 and math.min(d.rows - 8, 44) or 44
    local columns = math.max(2, math.floor(d.width / 170))
    local wide = (d.width - 2 * side) / columns
    for column = 1, columns - 1 do
      local x = side + column * wide
      d:line({x, head + 8, x, d.height}, 0.8, "ink", 0.13)
    end
    local reach = d.height * 0.42
    for y = 0, reach, 9 do
      for x = (y / 9) % 2 * 4.5, reach, 9 do
        local size = 5.5 * (1 - (x + y) / reach)
        if size > 0.8 then
          d:box(d.width - x - size / 2, d.height - y - size / 2, size, size, size / 2, "ink", 0.16)
        end
      end
    end
    double(d, head, 2.6, 0.9)
  end,
}
