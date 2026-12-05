/*  HAFIZ-TECH — Spot accessoires Apple 9:16
    Reconstruction After Effects (ExtendScript). Fichier > Scripts > Exécuter le fichier de script…
    Prérequis : dossier du projet contenant
      renders/HAFIZ-TECH_9x16_4K_SANS_TEXTE.mp4   (plaque propre, sans titres)
      assets/logo/H.png, AFIZ.png, TECH.png, PLUG.png  (calques du logo officiel, alpha)
      audio/HAFIZ-TECH_mix_-14LUFS.wav
    Crée : MAIN_9x16 (2160x3840, 30 fps, 49,1 s), SCREEN_LOGO (pré-compo écran, corner pin),
           TITRES (calques texte éditables), END_CARD.  Toutes les valeurs = celles du rendu livré.  */
(function () {
    app.beginUndoGroup("HAFIZ-TECH rebuild");
    var root = File($.fileName).parent.parent;
    function imp(rel) { var f = new File(root.fsName + "/" + rel); if (!f.exists) { alert("Manquant : " + rel); return null; }
        return app.project.importFile(new ImportOptions(f)); }
    function rgb(h) { return [parseInt(h.substr(1,2),16)/255, parseInt(h.substr(3,2),16)/255, parseInt(h.substr(5,2),16)/255]; }
    var BLUE = rgb("#123194"), CYAN = rgb("#4AA1CE"), NAVY = rgb("#0A163A"), NIGHT0 = rgb("#050810"), NIGHT1 = rgb("#091E56"), METAL = rgb("#BFC5CE");
    var W = 2160, H = 3840, FPS = 30, DUR = 49.1;
    var M = { B: 4.733, C1: 9.4, L: 11.233, E: 15.867, F: 19.067, G: 22.867, END: 41.1 };
    function ease(prop) { for (var k = 1; k <= prop.numKeys; k++) { var e = new KeyframeEase(0, 85);
        try { prop.setTemporalEaseAtKey(k, prop.value instanceof Array ? (function(){var a=[];for(var i=0;i<prop.value.length;i++)a.push(e);return a;})() : [e], prop.value instanceof Array ? (function(){var a=[];for(var i=0;i<prop.value.length;i++)a.push(e);return a;})() : [e]); } catch (x) {} } }

    var plate = imp("renders/HAFIZ-TECH_9x16_4K_SANS_TEXTE.mp4");
    var mix = imp("audio/HAFIZ-TECH_mix_-14LUFS.wav");
    var L = { H: imp("assets/logo/H.png"), AFIZ: imp("assets/logo/AFIZ.png"), TECH: imp("assets/logo/TECH.png"), PLUG: imp("assets/logo/PLUG.png") };

    /* ---------- LOGO_ANIM : logo officiel en 4 calques (jamais déformé) ---------- */
    var LW = 3960, LH = 1416;
    var logo = app.project.items.addComp("LOGO_ANIM", LW, LH, 1, 4, FPS);
    function wipe(layer, t0, dur) { var fx = layer.Effects.addProperty("ADBE Linear Wipe");
        fx.property("ADBE Linear Wipe-0002").setValue(270); fx.property("ADBE Linear Wipe-0003").setValue(120);
        var p = fx.property("ADBE Linear Wipe-0001"); p.setValueAtTime(t0, 100); p.setValueAtTime(t0 + dur, 0); ease(p); }
    var lt = logo.layers.add(L.TECH); wipe(lt, 0.70, 0.70);
    var la = logo.layers.add(L.AFIZ); wipe(la, 0.40, 0.70);
    var lp = logo.layers.add(L.PLUG); lp.opacity.setValueAtTime(0.5, 0); lp.opacity.setValueAtTime(1.0, 100); ease(lp.opacity);
    var lh = logo.layers.add(L.H); lh.opacity.setValueAtTime(0, 0); lh.opacity.setValueAtTime(0.7, 100);
    lh.scale.setValueAtTime(0, [92, 92]); lh.scale.setValueAtTime(0.7, [100, 100]); ease(lh.scale); ease(lh.opacity);
    // light sweep (CC Light Sweep) sur adjustment
    var sw = logo.layers.addSolid([1,1,1], "SWEEP", LW, LH, 1); sw.adjustmentLayer = true;
    var ls = sw.Effects.addProperty("CC Light Sweep"); var c = ls.property(1);
    c.setValueAtTime(1.30, [-400, LH/2]); c.setValueAtTime(1.85, [LW+400, LH/2]); ease(c);

    /* ---------- SCREEN_LOGO : contenu écran (power-on), corner pin sur la plaque E ---------- */
    var scr = app.project.items.addComp("SCREEN_LOGO", 900, 1950, 1, 3.2, FPS);
    var bg = scr.layers.addSolid([0.98,0.984,0.992], "WHITE_BLOOM", 900, 1950, 1);
    // ouverture blanche 1,30 s -> 1,85 s (dans le rendu : masque radial depuis le H ; ici fondu simple)
    bg.opacity.setValueAtTime(1.30, 0); bg.opacity.setValueAtTime(1.85, 100); ease(bg.opacity);
    var beam = scr.layers.addShape(); beam.name = "BEAM_CYAN";
    var g = beam.property("Contents").addProperty("ADBE Vector Group");
    var rct = g.property("Contents").addProperty("ADBE Vector Shape - Rect"); rct.property("Size").setValue([760, 4]);
    var fl = g.property("Contents").addProperty("ADBE Vector Graphic - Fill"); fl.property("Color").setValue(CYAN);
    beam.position.setValue([450, 915]); beam.scale.setValueAtTime(0.30, [0, 100]); beam.scale.setValueAtTime(0.85, [100, 100]);
    beam.opacity.setValueAtTime(0.85, 100); beam.opacity.setValueAtTime(1.2, 0); ease(beam.scale);
    beam.Effects.addProperty("ADBE Glo2");
    var lgS = scr.layers.add(logo); lgS.startTime = 1.05 - 0.0; lgS.scale.setValue([18.2, 18.2]); lgS.position.setValue([450, 915]);
    var dim = scr.layers.addSolid([0,0,0], "DIM_TO_LOCKSCREEN", 900, 1950, 1);
    dim.opacity.setValueAtTime(2.92, 0); dim.opacity.setValueAtTime(3.2, 82); ease(dim.opacity);

    /* ---------- MAIN ---------- */
    var main = app.project.items.addComp("MAIN_9x16", W, H, 1, DUR, FPS);
    main.layers.add(plate); if (mix) main.layers.add(mix);
    var s = main.layers.add(scr); s.startTime = M.E; s.blendingMode = BlendingMode.NORMAL;
    var cp = s.Effects.addProperty("ADBE Corner Pin");   // coins mesurés (plaque 4K, avant push-in)
    cp.property(1).setValue([532.0, 1281.7]); cp.property(2).setValue([1270.1, 1139.9]);
    cp.property(3).setValue([893.7, 2893.7]); cp.property(4).setValue([1702.7, 2715.3]);
    // NB : dans la plaque livrée, l'écran est déjà incrusté. Pour ré-animer, partir d'une plaque sans incrustation.

    /* ---------- TITRES (lower-third verre dépoli, zone sûre Reels/TikTok y=2780) ---------- */
    function lower(txt, t0, t1) {
        var tl = main.layers.addText(txt); var td = tl.property("Source Text").value;
        td.font = "InterDisplay-Bold"; td.fontSize = 104; td.fillColor = NAVY; td.justification = ParagraphJustification.CENTER_JUSTIFY; td.tracking = -10;
        tl.property("Source Text").setValue(td); tl.position.setValue([W/2, 2900]); tl.inPoint = t0; tl.outPoint = t1 + 0.45;
        tl.opacity.setValueAtTime(t0, 0); tl.opacity.setValueAtTime(t0 + 0.6, 100); tl.opacity.setValueAtTime(t1, 100); tl.opacity.setValueAtTime(t1 + 0.4, 0); ease(tl.opacity);
        tl.position.setValueAtTime(t0, [W/2, 2930]); tl.position.setValueAtTime(t0 + 0.8, [W/2, 2900]); ease(tl.position);
        var pill = main.layers.addShape(); pill.name = "PILL_" + txt; pill.moveAfter(tl);
        var gg = pill.property("Contents").addProperty("ADBE Vector Group");
        var rr = gg.property("Contents").addProperty("ADBE Vector Shape - Rect");
        var r = tl.sourceRectAtTime(t0 + 1, false); rr.property("Size").setValue([r.width + 140, 216]); rr.property("Roundness").setValue(108);
        gg.property("Contents").addProperty("ADBE Vector Graphic - Fill").property("Color").setValue([0.965,0.973,0.988]);
        pill.position.setValue([W/2, 2888]); pill.opacity.setValue(58); pill.inPoint = t0; pill.outPoint = t1 + 0.45;
        var adj = main.layers.addSolid([1,1,1], "FROST_" + txt, W, H, 1); adj.adjustmentLayer = true; adj.moveAfter(pill);
        adj.Effects.addProperty("ADBE Gaussian Blur 2").property(1).setValue(56); adj.trackMatteType = TrackMatteType.NONE;
        adj.inPoint = t0; adj.outPoint = t1 + 0.45; // matte : dupliquer PILL en alpha matte au-dessus de FROST
        // Animation mot à mot : Animateur de texte > Opacité + Position Y, Sélecteur basé sur les mots, Ease High 100.
        return tl;
    }
    lower("L’excellence technologique", 0.6, 4.35);
    lower("Chaque détail compte", M.B + 0.3, M.B + 3.1);
    lower("Protégez ce qui compte", M.C1 + 0.2, M.L + 1.9);
    lower("Technologie.   Protection.   Élégance.", M.F + 0.35, M.G + 1.15);

    /* ---------- END_CARD (8 s) ---------- */
    var ec = app.project.items.addComp("END_CARD", W, H, 1, 8, FPS);
    var bgE = ec.layers.addSolid(NIGHT0, "BG", W, H, 1); var rp = bgE.Effects.addProperty("ADBE Ramp");
    rp.property(1).setValue([W/2, 0]); rp.property(2).setValue(NIGHT1); rp.property(3).setValue([W/2, H]); rp.property(4).setValue(NIGHT0);
    var card = ec.layers.addShape(); card.name = "LOGO_CARD"; var cg = card.property("Contents").addProperty("ADBE Vector Group");
    var cr = cg.property("Contents").addProperty("ADBE Vector Shape - Rect"); cr.property("Size").setValue([1640, 560]); cr.property("Roundness").setValue(70);
    cg.property("Contents").addProperty("ADBE Vector Graphic - Fill").property("Color").setValue([1,1,1]);
    card.position.setValueAtTime(0.15, [W/2, 940]); card.position.setValueAtTime(1.05, [W/2, 880]); ease(card.position);
    card.opacity.setValueAtTime(0.15, 0); card.opacity.setValueAtTime(0.9, 100);
    var lgE = ec.layers.add(logo); lgE.startTime = 0.15; lgE.scale.setValue([35.6, 35.6]); lgE.position.setValue([W/2, 880]);
    function tx(t, y, sz, col, tin, font) { var l = ec.layers.addText(t); var d = l.property("Source Text").value;
        d.font = font || "InterDisplay-Bold"; d.fontSize = sz; d.fillColor = col; d.justification = ParagraphJustification.CENTER_JUSTIFY;
        l.property("Source Text").setValue(d); l.position.setValueAtTime(tin, [W/2, y + 40]); l.position.setValueAtTime(tin + 0.9, [W/2, y]);
        l.opacity.setValueAtTime(tin, 0); l.opacity.setValueAtTime(tin + 0.6, 100); ease(l.position); return l; }
    tx("POUR VOUS EN PROCURER,", 1480, 128, [1,1,1], 1.25);
    tx("UNE SEULE ADRESSE !", 1635, 128, CYAN, 1.40);
    tx("A D R E S S E", 1855, 46, METAL, 1.85, "Inter-SemiBold");
    tx("Gare SAMSUNG – Treichville", 2125, 92, [1,1,1], 2.05, "Inter-SemiBold");
    tx("Box 315-316", 2245, 92, [1,1,1], 2.15, "Inter-SemiBold");
    tx("Abidjan – Côte d’Ivoire", 2360, 72, METAL, 2.25, "Inter-Medium");
    tx("C O N T A C T S", 2575, 46, METAL, 2.45, "Inter-SemiBold");
    tx("+225 07 07 97 62 94", 2740, 120, [1,1,1], 2.60);
    tx("+225 01 01 01 28 95", 2900, 120, [1,1,1], 2.75);
    var e = main.layers.add(ec); e.startTime = M.END;
    main.openInViewer();
    app.endUndoGroup();
})();
