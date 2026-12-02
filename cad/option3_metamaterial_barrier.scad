// ============================================================================
// Option 3: Sub-500 Hz Multi-Alloy Fe-SMA & Graded High-Z Metamaterial Barrier
// Parametric 3D CAD Assembly (Perimeter Gasket Segment + Double-Wall Frame)
//
// Author: Abhishek Singh
// ORCID: https://orcid.org/0009-0004-6913-096X
// GitHub: https://github.com/Abhishek1033ubuntu
// AI Collaborative Support: Google Gemini AI Support Collaboration
// Units: Millimeters (mm)
// ============================================================================

$fn = 64;

// --- 1. GLOBAL ASSEMBLY PARAMETERS ---
segment_length   = 180.0;
gasket_width     = 24.0;
cavity_depth     = 20.0;
skin_thickness   = 1.8;
liner_thickness  = 1.2;
explode_offset   = 0.0;

// --- 2. STAGE 5 VERIFIED Fe-SMA FLEXURE & SNUBBER DIMENSIONS (mm) ---
// [Length L, Width w, Thickness t, Snubber Gap, Y-offset]
sma_bands = [
    [29.60, 4.00, 0.35, 1.92, -6.5],
    [44.01, 4.50, 0.40, 3.43,  0.0],
    [40.50, 5.00, 0.45, 2.44,  6.5]
];

// --- 3. STAGE 3/5 VERIFIED GRADED HIGH-Z WC CORE-SHELL DIMENSIONS (mm) ---
// [Core Diameter, Outer Shell Diameter, X-position]
wc_stages = [
    [3.63, 15.50,  22.0],
    [3.66, 10.69,  52.0],
    [3.60,  7.86,  78.0],
    [3.60,  6.14, 102.0],
    [3.63,  5.13, 124.0]
];

// ============================================================================
// MODULE A: CLOSED-CELL FLUOROSILICONE PERIMETER BOOT WITH POCKETS
// ============================================================================
module fluorosilicone_boot() {
    color([0.16, 0.36, 0.42, 0.72])
    difference() {
        translate([0, -gasket_width/2, 0])
            cube([segment_length, gasket_width, cavity_depth]);

        translate([6.0, -gasket_width/2 + 2.2, 2.0])
            cube([segment_length - 12.0, gasket_width - 4.4, 7.5]);

        for (st = wc_stages) {
            outer_d = st[1];
            x_pos   = st[2];
            translate([x_pos, 0, cavity_depth - outer_d/2 - 1.5])
                sphere(d = outer_d + 0.2);
        }
    }
}

// ============================================================================
// MODULE B: MULTI-ALLOY Fe-SMA MICRO-BOUNDARY FLEXURES + SNUBBER STOPS
// ============================================================================
module fesma_flexure_array() {
    for (i = [0 : len(sma_bands) - 1]) {
        L_sma   = sma_bands[i][0];
        w_sma   = sma_bands[i][1];
        t_sma   = sma_bands[i][2];
        gap_snb = sma_bands[i][3];
        y_off   = sma_bands[i][4];
        x_start = 12.0 + i * 48.0;

        color([0.25, 0.28, 0.32])
        translate([x_start - 4.0, y_off - w_sma/2 - 0.5, 2.2])
            cube([4.0, w_sma + 1.0, 4.5]);

        color([0.78, 0.52, 0.22])
        translate([x_start, y_off - w_sma/2, 4.2])
            cube([L_sma, w_sma, t_sma]);

        color([0.45, 0.48, 0.52])
        translate([x_start + L_sma - 5.0, y_off - w_sma/2, 4.2 + t_sma])
            cube([5.0, w_sma, 1.8]);

        color([0.85, 0.22, 0.22]) {
            translate([x_start + L_sma - 4.5, y_off - w_sma/2, 4.2 + t_sma + 1.8 + gap_snb])
                cube([4.0, w_sma, 1.2]);
            translate([x_start + L_sma - 4.5, y_off - w_sma/2, 4.2 - gap_snb - 1.2])
                cube([4.0, w_sma, 1.2]);
        }
    }
}

// ============================================================================
// MODULE C: 5-STAGE GRADED HIGH-Z WC CORE-SHELL INCLUSIONS
// ============================================================================
module graded_high_z_cores() {
    for (st = wc_stages) {
        core_d  = st[0];
        outer_d = st[1];
        x_pos   = st[2];
        z_pos   = cavity_depth - outer_d/2 - 1.5;

        color([0.20, 0.68, 0.60, 0.55])
        translate([x_pos, 0, z_pos])
            sphere(d = outer_d);

        color([0.22, 0.22, 0.26])
        translate([x_pos, 0, z_pos])
            sphere(d = core_d);
    }
}

// ============================================================================
// MODULE D: OUTER SKIN, 20 mm FELT-DAMPED CAVITY & INTERIOR LINER
// ============================================================================
module double_wall_enclosure_frame() {
    color([0.75, 0.78, 0.82])
    translate([0, -gasket_width/2 - 12.0, -skin_thickness - explode_offset])
        cube([segment_length, gasket_width + 24.0, skin_thickness]);

    color([0.92, 0.86, 0.62, 0.65])
    translate([0, gasket_width/2, 0])
        cube([segment_length, 12.0, cavity_depth]);

    color([0.65, 0.72, 0.78])
    translate([0, -gasket_width/2 - 12.0, cavity_depth + explode_offset])
        cube([segment_length, gasket_width + 24.0, liner_thickness]);
}

// ============================================================================
// RENDER FULL ASSEMBLY
// ============================================================================
union() {
    double_wall_enclosure_frame();
    fluorosilicone_boot();
    fesma_flexure_array();
    graded_high_z_cores();
}
