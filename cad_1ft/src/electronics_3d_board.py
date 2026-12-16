"""Detailed 3D Electronics Circuit Model (ESP32, LM2596, Relay, IRLZ44N, Diodes, Fuse, DFPlayer, RTC, MicroSD, 3S 18650).

Designed with text-to-cad (build123d) both as a standalone inspectable 3D circuit model
(`electronics_circuit_3d`) and as the core controller sub-assembly inside the 1x1x1 ft Smart Cradle.
"""

import build123d as bd
from bd_materials import metals, plastics
from cad import model
from cad.build123d import mass, materials

from specs import CROSS_TIE_Z, DECK_TOP_Z, LEG_HALF_X, TUBE_OD


@model
def electronics_circuit_3d():
    """Standalone detailed 3D ESP32 + power/safety circuit assembly (112 x 76 x 34 mm tray)."""
    parts = []
    tray_l, tray_w, tray_h = 112.0, 76.0, 34.0
    pcb_l, pcb_w, pcb_t = 106.0, 70.0, 1.6
    pcb_z = 4.0
    z_top = pcb_z + pcb_t  # 5.6 mm PCB top surface

    # 1. Cutaway ABS Safety Enclosure Base Tray (2 mm walls, open top + transparent acrylic lid)
    outer = bd.Pos(0, 0, tray_h / 2.0) * bd.Box(tray_l, tray_w, tray_h)
    outer = outer.fillet(2.5, outer.edges().filter_by(bd.Axis.Z))
    inner = bd.Pos(0, 0, tray_h / 2.0 + 2.0) * bd.Box(tray_l - 4.0, tray_w - 4.0, tray_h)
    tray = outer - inner
    tray.label = "abs_circuit_tray"
    tray.material = plastics.abs_()
    tray.color = "#1e293b"
    parts.append(tray)

    # Clear acrylic top inspection window (raised cleanly at Z=34..36 mm)
    pmma_lid = plastics.pmma()
    pmma_lid.pbr = pmma_lid.pbr.override(transmission=0.86, opacity=0.28, roughness=0.06)
    lid = bd.Pos(0, 0, tray_h + 1.0) * bd.Box(tray_l - 1.0, tray_w - 1.0, 2.0)
    lid.label = "circuit_clear_cover"
    lid.material = pmma_lid
    lid.color = "#cbd5e1"
    parts.append(lid)

    # 4x Brass M3 Standoffs supporting PCB
    for sx in (-48.0, 48.0):
        for sy in (-30.0, 30.0):
            st = bd.Pos(sx, sy, 3.0) * bd.Cylinder(2.2, 2.0)
            st.label = f"standoff_{int(sx)}_{int(sy)}"
            st.material = metals.brass()
            parts.append(st)

    # 2. Main 1.6 mm FR4 Carrier PCB + Copper Power Traces
    pcb = bd.Pos(0, 0, pcb_z + pcb_t / 2.0) * bd.Box(pcb_l, pcb_w, pcb_t)
    pcb.label = "carrier_pcb_fr4"
    pcb.material = materials.soldermask_green()
    parts.append(pcb)

    # Decorative/functional 3D copper bus bars on PCB top (+12V_BUS & +5V_LOGIC)
    bus_12v = bd.Pos(8.0, -32.0, z_top + 0.15) * bd.Box(78.0, 2.2, 0.3)
    bus_12v.label = "trace_12v_bus"
    bus_12v.material = materials.bare_copper()
    parts.append(bus_12v)

    bus_5v = bd.Pos(-14.0, 1.5, z_top + 0.15) * bd.Box(68.0, 1.8, 0.3)
    bus_5v.label = "trace_5v_rail"
    bus_5v.material = materials.enig()
    parts.append(bus_5v)

    # 3. U1: ESP32 DevKit V1 (-22, +16)
    ex, ey = -22.0, 16.0
    esp_pcb = bd.Pos(ex, ey, z_top + 2.8) * bd.Box(52.0, 26.0, 1.6)
    esp_pcb.label = "esp32_pcb"
    esp_pcb.material = materials.soldermask_matte_black()
    parts.append(esp_pcb)

    rf_shield = bd.Pos(ex - 15.0, ey, z_top + 5.2) * bd.Box(18.0, 16.0, 3.2)
    rf_shield.label = "esp_wroom32_shield"
    rf_shield.material = metals.aluminum()
    parts.append(rf_shield)

    usb_port = bd.Pos(ex + 23.0, ey, z_top + 4.8) * bd.Box(6.0, 7.5, 2.4)
    usb_port.label = "esp32_micro_usb"
    usb_port.material = metals.stainless()
    parts.append(usb_port)

    for hdr_y in (ey - 11.5, ey + 11.5):
        hdr = bd.Pos(ex, hdr_y, z_top + 1.0) * bd.Box(38.0, 2.5, 2.0)
        hdr.label = f"esp32_hdr_{'s' if hdr_y < ey else 'n'}"
        hdr.material = metals.gold()
        parts.append(hdr)

    # 4. U2: LM2596S 5V Buck Converter (-28, -20)
    bx, by = -28.0, -20.0
    buck_pcb = bd.Pos(bx, by, z_top + 0.8) * bd.Box(42.0, 20.0, 1.6)
    buck_pcb.label = "lm2596_pcb"
    buck_pcb.material = materials.soldermask("blue")
    parts.append(buck_pcb)

    toroid = bd.Pos(bx + 6.0, by, z_top + 4.6) * bd.Cylinder(5.5, 6.0)
    toroid.label = "lm2596_inductor"
    toroid.material = metals.copper()
    parts.append(toroid)

    ic_buck = bd.Pos(bx - 10.0, by, z_top + 3.6) * bd.Box(10.0, 9.0, 4.0)
    ic_buck.label = "lm2596_ic"
    ic_buck.material = materials.mold_compound()
    parts.append(ic_buck)

    # 5. K1: 5V Safety Relay (+12, -21) + Q1 2N2222
    kx, ky = 12.0, -21.0
    relay_cube = bd.Pos(kx, ky, z_top + 7.5) * bd.Box(19.0, 15.0, 15.0)
    relay_cube.label = "relay_k1_5v"
    relay_cube.material = plastics.abs_()
    relay_cube.color = "#0284c7"
    parts.append(relay_cube)

    term_k1 = bd.Pos(kx, ky + 11.0, z_top + 4.5) * bd.Box(15.0, 6.0, 9.0)
    term_k1.label = "relay_screw_terminal"
    term_k1.material = plastics.abs_()
    term_k1.color = "#16a34a"
    parts.append(term_k1)

    # 6. Q2: IRLZ44N MOSFET + Heatsink + 1N5822 Diodes + F1 Glass Fuse + C1/C4 Caps (+39, -18)
    fet_body = bd.Pos(36.0, -22.0, z_top + 5.0) * bd.Box(10.0, 4.5, 10.0)
    fet_body.label = "mosfet_irlz44n"
    fet_body.material = materials.mold_compound()
    parts.append(fet_body)

    heatsink = bd.Pos(36.0, -26.5, z_top + 8.5) * bd.Box(14.0, 3.5, 17.0)
    heatsink.label = "mosfet_heatsink"
    heatsink.material = metals.aluminum()
    parts.append(heatsink)

    for dy, lbl in ((-12.0, "diode_d1_1n5822"), (-6.0, "diode_d2_1n5822")):
        d = bd.Pos(36.0, dy, z_top + 2.5) * bd.Rot(0, 90, 0) * bd.Cylinder(2.2, 8.5)
        d.label = lbl
        d.material = materials.mold_compound()
        parts.append(d)

    fuse_glass = bd.Pos(47.0, -14.0, z_top + 3.0) * bd.Rot(90, 0, 0) * bd.Cylinder(2.5, 18.0)
    fuse_glass.label = "fuse_f1_glass"
    fuse_glass.material = metals.stainless()
    fuse_glass.color = "#fde68a"
    parts.append(fuse_glass)

    c1_cap = bd.Pos(24.0, -6.0, z_top + 6.5) * bd.Cylinder(4.5, 13.0)
    c1_cap.label = "cap_c1_1000uf"
    c1_cap.material = plastics.abs_()
    c1_cap.color = "#0f172a"
    parts.append(c1_cap)

    c4_cap = bd.Pos(-2.0, -14.0, z_top + 5.5) * bd.Cylinder(3.8, 11.0)
    c4_cap.label = "cap_c4_470uf"
    c4_cap.material = plastics.abs_()
    c4_cap.color = "#1e293b"
    parts.append(c4_cap)

    # 7. U5: DFPlayer Mini (+15, +17) + U7: DS3231 RTC (+40, +21) + U6: MicroSD (+40, +6)
    df_pcb = bd.Pos(15.0, 17.0, z_top + 3.0) * bd.Box(20.0, 20.0, 6.0)
    df_pcb.label = "dfplayer_mini"
    df_pcb.material = materials.soldermask_matte_black()
    parts.append(df_pcb)

    rtc_pcb = bd.Pos(40.0, 21.0, z_top + 1.0) * bd.Box(21.0, 16.0, 2.0)
    rtc_pcb.label = "ds3231_rtc_pcb"
    rtc_pcb.material = materials.soldermask("blue")
    parts.append(rtc_pcb)

    cr2032 = bd.Pos(40.0, 21.0, z_top + 3.6) * bd.Cylinder(7.5, 3.2)
    cr2032.label = "rtc_cr2032_cell"
    cr2032.material = metals.stainless()
    parts.append(cr2032)

    sd_mod = bd.Pos(40.0, 6.0, z_top + 2.2) * bd.Box(22.0, 11.0, 4.4)
    sd_mod.label = "microsd_module"
    sd_mod.material = materials.soldermask("blue")
    parts.append(sd_mod)

    # 8. Front (+Y) Bezel Controls: E-Stop (SW1), Rocking (SW2), Ack (SW3), Buzzer (BZ1), LED (D7)
    estop_collar = bd.Pos(36.0, tray_w / 2.0 + 1.5, 17.0) * bd.Rot(90, 0, 0) * bd.Cylinder(6.5, 3.0)
    estop_collar.label = "estop_collar"
    estop_collar.material = plastics.abs_()
    estop_collar.color = "#facc15"
    parts.append(estop_collar)

    estop_cap = bd.Pos(36.0, tray_w / 2.0 + 5.5, 17.0) * bd.Rot(90, 0, 0) * bd.Cylinder(8.5, 5.0)
    estop_cap.label = "estop_button_sw1"
    estop_cap.material = plastics.abs_()
    estop_cap.color = "#e11d48"
    parts.append(estop_cap)

    btn_rock = bd.Pos(-18.0, tray_w / 2.0 + 1.5, 17.0) * bd.Rot(90, 0, 0) * bd.Cylinder(3.5, 3.0)
    btn_rock.label = "btn_rock_sw2"
    btn_rock.material = plastics.abs_()
    btn_rock.color = "#10b981"
    parts.append(btn_rock)

    btn_ack = bd.Pos(-4.0, tray_w / 2.0 + 1.5, 17.0) * bd.Rot(90, 0, 0) * bd.Cylinder(3.5, 3.0)
    btn_ack.label = "btn_ack_sw3"
    btn_ack.material = plastics.abs_()
    btn_ack.color = "#38bdf8"
    parts.append(btn_ack)

    buzzer = bd.Pos(14.0, tray_w / 2.0 + 2.5, 17.0) * bd.Rot(90, 0, 0) * bd.Cylinder(5.5, 5.0)
    buzzer.label = "piezo_buzzer_bz1"
    buzzer.material = plastics.abs_()
    buzzer.color = "#0f172a"
    parts.append(buzzer)

    alarm_led = bd.Pos(-36.0, tray_w / 2.0 + 1.5, 17.0) * bd.Rot(90, 0, 0) * bd.Cylinder(2.5, 3.0)
    alarm_led.label = "alarm_led_d7"
    alarm_led.material = materials.led_lens("red")
    parts.append(alarm_led)

    asm = bd.Compound(children=parts, label="electronics_circuit_3d")
    mass(asm, 310.0)
    return asm


@model
def cradle_electronics_1ft():
    """Places the 3D circuit assembly on the deck + 3-cell 18650 pack + round speaker (stationary base, no HC-SR04)."""
    parts = []

    # 1. Main 3D Circuit Board Assembly seated at X = +62, Y = 0, Z = DECK_TOP_Z (54 mm, clears M6 lock rod)
    board = bd.Pos(62.0, 0.0, DECK_TOP_Z) * electronics_circuit_3d().shape
    board.label = "main_circuit_box"
    parts.append(board)

    # 2. Realistic Under-Deck 3S 18650 Pack: Matte Cradle + 3 Cylindrical Li-Ion Cells (Z = 22..41.8 mm < 42)
    batt_base = bd.Pos(62.0, 0.0, 22.8) * bd.Box(68.0, 58.0, 2.0)
    batt_base = batt_base.fillet(1.5, batt_base.edges().filter_by(bd.Axis.Z))
    batt_base.label = "battery_holder_base"
    batt_base.material = plastics.abs_()
    batt_base.color = "#1e293b"
    mass(batt_base, 30.0)
    parts.append(batt_base)

    for idx, cy in enumerate((-18.5, 0.0, 18.5)):
        cell = bd.Pos(62.0, cy, 33.0) * bd.Rot(0, 90, 0) * bd.Cylinder(8.8, 65.0)
        cell.label = f"cell_18650_{idx + 1}"
        cell.material = plastics.pe()
        cell.color = "#059669"
        mass(cell, 48.0)
        parts.append(cell)

    bms_strip = bd.Pos(95.5, 0.0, 33.0) * bd.Box(2.0, 52.0, 14.0)
    bms_strip.label = "battery_3s_bms_pcb"
    bms_strip.material = materials.soldermask_green()
    mass(bms_strip, 21.0)
    parts.append(bms_strip)

    # 3. Round Acoustic 3W 4-Ohm Lullaby Speaker Pod at X = -72, Y = +48, Z = DECK_TOP_Z
    spk_body = bd.Pos(-72.0, 48.0, DECK_TOP_Z + 11.0) * bd.Cylinder(21.0, 22.0)
    spk_body.label = "speaker_3w_4ohm"
    spk_body.material = plastics.abs_()
    spk_body.color = "#1e293b"
    mass(spk_body, 75.0)
    parts.append(spk_body)

    spk_cone = bd.Pos(-72.0, 48.0, DECK_TOP_Z + 23.0) * bd.Cylinder(15.5, 1.4)
    spk_cone.label = "speaker_grille_ring"
    spk_cone.material = metals.aluminum()
    mass(spk_cone, 10.0)
    parts.append(spk_cone)

    return bd.Compound(children=parts, label="cradle_electronics_1ft")


if __name__ == "__main__":
    electronics_circuit_3d()
    cradle_electronics_1ft()
