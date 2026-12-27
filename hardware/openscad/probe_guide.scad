// StemPulse: drilling guide that keeps two needle probes parallel at a set spacing
// CAD drafted. Rendered to STL; not sliced or printed. Check every dimension against the real part first.

// ---------- material profile: https://oasisagritech.org/designs/print-guide/ ----------
// Starting values, not print-tested. Export mating parts with the same profile.
material_profile = "PLA_BENCH";  // "PLA_BENCH" (geometry as drawn) | "PETG_FIELD" | "ASA_FIELD"
shrink_comp = -1;                // added size in percent; -1 = profile value (ASA 0.3, others 0)
fit_clearance = -1;              // added radial clearance in mm on sliding and snap fits; -1 = profile value
mat_shrink = shrink_comp >= 0 ? shrink_comp : material_profile == "ASA_FIELD" ? 0.3 : 0;
mat_fit = fit_clearance >= 0 ? fit_clearance : material_profile == "ASA_FIELD" ? 0.2 : material_profile == "PETG_FIELD" ? 0.1 : 0;
assert(material_profile == "PLA_BENCH" || material_profile == "PETG_FIELD" || material_profile == "ASA_FIELD", "unknown material_profile");
module mat_scale() { scale((1 + mat_shrink / 100) * [1, 1, 1]) children(); }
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
    translate([0,0,-1]) cylinder(d=needle_d+0.2+2*mat_fit, h=guide_h+2, $fn=32);
    translate([0,spacing,-1]) cylinder(d=needle_d+0.2+2*mat_fit, h=guide_h+2, $fn=32);
  }
}
mat_scale() guide();
