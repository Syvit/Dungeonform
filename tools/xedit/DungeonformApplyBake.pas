{
  DungeonformApplyBake.pas — SSEEdit helper (BL-44)

  Purpose
  -------
  Mundusform CaptureArea writes UndauntedRift.pas which always does:
    cell := createRecord(GetFile(e), 'CELL');
  i.e. it creates a *new* CELL when you run Process on a selected CELL.

  For Dungeonform batch baked variety we often want to apply a capture into a
  *pre-created* interior cell (EditorID like DFDungeon_Seed_1).

  This script is the apply-to-selected-cell wrapper. It does NOT embed ref data.
  Workflow:

    1. Capture in SE → Documents\...\SKSE\UndauntedRift.pas
    2. Optional: python tools/xedit/patch_pas_use_selected_cell.py UndauntedRift.pas
       → writes UndauntedRift_SelectedCell.pas (rewrites createRecord → use e)
    3. Copy that .pas into SSEEdit Edit Scripts
    4. Select the destination CELL in your bake ESP
    5. Apply the patched script
    6. CKPE navmesh polish

  If you have not patched, use stock UndauntedRift.pas (creates a new CELL) and
  rename/move content manually — slower but proven upstream.

  Status: scaffold helper. Full automation needs a captured .pas fixture from SE.
}

unit userscript;

uses SkyrimUtils, mteFunctions;

function Initialize: integer;
begin
  Result := 0;
  AddMessage('DungeonformApplyBake: select a CELL, then prefer a *patched* Capture .pas');
  AddMessage('See tools/xedit/README.md in the Dungeonform repo.');
end;

function Process(e: IInterface): integer;
begin
  Result := 0;
  if Signature(e) <> 'CELL' then begin
    AddMessage('Skip non-CELL: ' + FullPath(e));
    Exit;
  end;
  AddMessage('Selected CELL: ' + FullPath(e));
  AddMessage('EDID=' + GetElementEditValues(e, 'EDID'));
  AddMessage('This stub does not inject refs. Apply a patched UndauntedRift*.pas instead.');
end;

function Finalize: integer;
begin
  Result := 0;
  FinalizeUtils();
end;

end.
