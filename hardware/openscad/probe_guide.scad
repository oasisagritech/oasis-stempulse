// StemPulse: drilling guide that keeps two needle probes parallel at a set spacing
// CAD drafted. Rendered to STL; not sliced or printed. Check every dimension against the real part first.
spacing = 100;   // mm between upper (heated) and lower (reference) probe, along the stem
needle_d = 2;     // mm, measure yours
guide_h = 15;
module guide() {
  difference() {
    translate([-10,-8,0]) cube([20, spacing+16, guide_h]);
    translate([0,0,-1]) cylinder(d=needle_d+0.2, h=guide_h+2, $fn=32);
    translate([0,spacing,-1]) cylinder(d=needle_d+0.2, h=guide_h+2, $fn=32);
  }
}
guide();
