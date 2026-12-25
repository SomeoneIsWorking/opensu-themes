-- A tube screen: a glow in the middle and scanlines from top to bottom.

return {
  ground = function(d)
    local band = d.height / 2
    d:box(0, 0, d.width, band, 0, "selected", 0, "selected", 0.22)
    d:box(0, band, d.width, band, 0, "selected", 0.22, "selected", 0)
    local gap = math.max(4, d.height / 300)
    for y = 0, d.height, gap do
      d:line({0, y, d.width, y}, 1, "accent", 0.07)
    end
  end,
}
