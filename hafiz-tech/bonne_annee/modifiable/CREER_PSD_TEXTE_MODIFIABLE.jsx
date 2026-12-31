// Hafiz-Tech · Bonne année 2027 — script Photoshop : Fichier > Scripts > Parcourir… et choisir ce fichier.
// Il crée le document 4961 x 6201 avec les calques image + des calques TEXTE modifiables.
#target photoshop
app.preferences.rulerUnits = Units.PIXELS; app.preferences.typeUnits = TypeUnits.PIXELS;
var dir = File($.fileName).parent;
var doc = app.documents.add(4961, 6201, 72, "Hafiz Bonne annee 2027", NewDocumentMode.RGB, DocumentFill.TRANSPARENT);
function place(name, label){
  var f = File(dir + "/" + name); var src = app.open(f);
  src.selection.selectAll(); if (src.layers.length>1) src.mergeVisibleLayers();
  src.activeLayer.duplicate(doc, ElementPlacement.PLACEATBEGINNING); src.close(SaveOptions.DONOTSAVECHANGES);
  app.activeDocument = doc; doc.layers[0].name = label;
}
function rgb(h){var c=new SolidColor();c.rgb.hexValue=h;return c;}
function fontOK(ps){ try { return app.fonts.getByName(ps).postScriptName; } catch(e){ return null; } }
var BOLD = fontOK("Jost-ExtraBold") || fontOK("Montserrat-ExtraBold") || fontOK("Arial-BoldMT") || "ArialMT";
var REG  = fontOK("Jost-Medium") || fontOK("Montserrat-Medium") || fontOK("ArialMT") || "ArialMT";
function txt(label, s, x, y, size, color, font, tracking){
  var l = doc.artLayers.add(); l.kind = LayerKind.TEXT; l.name = label;
  var t = l.textItem; t.contents = s; t.font = font; t.size = new UnitValue(size, "px");
  t.color = rgb(color); t.justification = Justification.CENTER; t.position = [x, y];
  if (tracking) t.tracking = tracking;
  return l;
}
place("fond_photo.jpg", "Fond photo");
place("entete.png", "En-tête");
place("pied_de_page.png", "Pied de page");
var k = 4.59352;
txt("Titre 1", "Bonne et Heureuse", 540*k, 222*k, 70*k, "FFFFFF", BOLD, -10);
txt("Titre 2", "Année 2027", 540*k, 352*k, 140*k, "F6D978", BOLD, -20);
txt("Vœux titre", "MEILLEURS VŒUX", 544*k, 1036*k, 30*k, "F6D978", BOLD, 260);
txt("Vœux ligne 1", "Toute l’équipe Hafiz-Tech vous souhaite une année pleine de santé, de réussite et", 540*k, 1078*k, 26*k, "FFFFFF", REG, 0);
txt("Vœux ligne 2", "de bonheur. Merci pour votre fidélité !", 540*k, 1114*k, 26*k, "FFFFFF", REG, 0);
alert("Document prêt : les calques Titre et Vœux sont des textes modifiables.");
