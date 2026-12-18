// StemPulse: drilling guide that keeps two needle probes parallel at a set spacing
// CAD drafted. Rendered to STL; not sliced or printed. Check every dimension against the real part first.
spacing = 100;   // mm between upper (heated) and lower (reference) probe, along the stem
needle_d = 2;     // mm, measure yours
guide_h = 15;
// Revision 3: two full-height bosses (the 15 mm needle bores are unchanged) joined by a T-section bar:
// 20 x 3 mm base on the stem side, 5 mm web, 3 mm fillets. Rounded corners, 0.6 mm bed chamfer.
$fn = 32;
module rr2d(w, d, r) { hull() for (x = [r, w - r], y = [r, d - r]) translate([x, y]) circle(r = r); }
module bed_ch(h, ch = 0.6) {   // extrude a 2D outline with a 0.6 mm chamfer on the bed edge
  hull() {
    linear_extrude(height = ch) offset(delta = -ch) children();
    translate([0, 0, ch]) linear_extrude(height = h - ch) children();
  }
}
module guide() {
  difference() {
    union() {
      for (y = [-8, spacing - 8]) translate([0, 0, 0]) bed_ch(guide_h) translate([-10, y]) rr2d(20, 16, 5);
      // T-section bar between the bosses
      translate([0, spacing - 8 + 1, 0]) rotate([90, 0, 0]) linear_extrude(height = spacing - 16 + 2)
        offset(r = -3) offset(r = 3) union() {
          translate([-10, 0]) rr2d(20, 3, 1);
          translate([-10, 0]) square([20, 1.5]);
          translate([-2.5, 0]) square([5, guide_h - 2.5]);
          translate([0, guide_h - 2.5]) circle(r = 2.5);
        }
    }
    translate([0,0,-1]) cylinder(d=needle_d+0.2, h=guide_h+2, $fn=32);
    translate([0,spacing,-1]) cylinder(d=needle_d+0.2, h=guide_h+2, $fn=32);
  }
}
guide();
