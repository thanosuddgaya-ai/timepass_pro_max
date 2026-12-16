"""ABS Safety Enclosure (ESP32, BMS, Fuse, Relay, E-Stop), DFPlayer Speaker & HC-SR04 Sensor."""

import build123d as bd
from bd_materials import metals, plastics
from cad import model
from cad.build123d import mass, materials

from specs import CROSS_TIE_Z, LEG_HALF_X, STOP_LEG_Y, TUBE_OD


@model
def cradle_electronics():
    """Hollow ABS safety enclosure (2.5mm wall), DFPlayer speaker box and HC-SR04 collision sensor."""
    deck_top_z = CROSS_TIE_Z + TUBE_OD / 2.0
    parts = []

    # 1. Hollow 2.5mm ABS Safety Enclosure (180 x 120 x 65 mm) on X = +150 transverse bar
    ex, ey, ez = 150.0, 0.0, deck_top_z + 32.5
    outer = (bd.Pos(ex, ey, ez) * bd.Box(180.0, 120.0, 65.0))
    outer = outer.fillet(4.0, outer.edges().filter_by(bd.Axis.Z))
    inner = bd.Pos(ex, ey, ez) * bd.Box(175.0, 115.0, 60.0)
    abs_box = outer - inner
    abs_box.label = "abs_safety_enclosure"
    abs_box.material = plastics.abs_()
    abs_box.color = "#1e3a8a"
    mass(abs_box, 520.0)  # ABS housing + internal ESP32, 3S 18650 pack, BMS, SMPS, relay, fuse (~0.52 kg)
    parts.append(abs_box)

    # Tactile E-Stop Mushroom Cutoff Switch on front (+Y) / top edge (flush mating)
    estop_base = bd.Pos(ex + 60.0, ey + 64.0, ez + 10.0) * bd.Rot(90, 0, 0) * bd.Cylinder(12.0, 8.0)
    estop_base.label = "estop_collar"
    estop_base.material = plastics.abs_()
    estop_base.color = "#facc15"
    parts.append(estop_base)

    estop_cap = bd.Pos(ex + 60.0, ey + 73.0, ez + 10.0) * bd.Rot(90, 0, 0) * bd.Cylinder(16.0, 10.0)
    estop_cap.label = "estop_button"
    estop_cap.material = plastics.abs_()
    estop_cap.color = "#e11d48"
    parts.append(estop_cap)

    # Tactile Rocking ON/OFF & Adult Acknowledge Buttons + 5mm RGB Status LED
    btn_on = bd.Pos(ex - 45.0, ey + 63.0, ez + 10.0) * bd.Rot(90, 0, 0) * bd.Cylinder(6.0, 6.0)
    btn_on.label = "rock_toggle_btn"
    btn_on.material = plastics.abs_()
    btn_on.color = "#10b981"
    parts.append(btn_on)

    btn_ack = bd.Pos(ex - 15.0, ey + 63.0, ez + 10.0) * bd.Rot(90, 0, 0) * bd.Cylinder(6.0, 6.0)
    btn_ack.label = "adult_ack_btn"
    btn_ack.material = plastics.abs_()
    btn_ack.color = "#38bdf8"
    parts.append(btn_ack)

    led = bd.Pos(ex + 18.0, ey + 62.5, ez + 10.0) * bd.Rot(90, 0, 0) * bd.Cylinder(3.0, 5.0)
    led.label = "rgb_alert_led"
    led.material = materials.led_lens("green")
    parts.append(led)

    # 2. Hollow DFPlayer Mini MP3 + 3W 4-Ohm Speaker Box on X = -150, Y = +115 transverse bar
    spk_x, spk_y, spk_z = -150.0, 115.0, deck_top_z + 26.0
    spk_outer = bd.Pos(spk_x, spk_y, spk_z) * bd.Box(86.0, 72.0, 52.0)
    spk_outer = spk_outer.fillet(3.0, spk_outer.edges().filter_by(bd.Axis.Z))
    spk_box = spk_outer - (bd.Pos(spk_x, spk_y, spk_z) * bd.Box(81.0, 67.0, 47.0))
    spk_box.label = "dfplayer_speaker_box"
    spk_box.material = plastics.abs_()
    spk_box.color = "#4c1d95"
    mass(spk_box, 140.0)  # ABS box + 3W 4-ohm driver + DFPlayer Mini (~0.14 kg)
    parts.append(spk_box)

    spk_cone = bd.Pos(spk_x, spk_y + 37.5, spk_z) * bd.Rot(90, 0, 0) * bd.Cylinder(20.0, 3.0)
    spk_cone.label = "speaker_3w_grille"
    spk_cone.material = plastics.abs_()
    spk_cone.color = "#0f172a"
    parts.append(spk_cone)

    # 3. HC-SR04 Ultrasonic Collision Sensor mounted cleanly on Right Front Leg at Z = 420 mm
    ux, uy, uz = LEG_HALF_X, 136.0, 420.0
    hc_pcb = bd.Pos(ux, uy, uz) * bd.Box(45.0, 4.0, 20.0)
    hc_pcb.label = "hcsr04_pcb"
    hc_pcb.material = materials.soldermask("blue")
    parts.append(hc_pcb)

    for tx_off, lbl in ((-13.0, "hcsr04_tx"), (13.0, "hcsr04_rx")):
        trans = bd.Pos(ux + tx_off, uy + 8.0, uz) * bd.Rot(90, 0, 0) * bd.Cylinder(8.0, 12.0)
        trans.label = lbl
        trans.material = metals.aluminum()
        parts.append(trans)

    return bd.Compound(children=parts, label="cradle_electronics")


if __name__ == "__main__":
    cradle_electronics()
