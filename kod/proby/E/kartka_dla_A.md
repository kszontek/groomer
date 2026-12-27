Kartka na drzwiach pokazuje ten sam stan z obu stron (sprawdzone w kopii E, 4 ujecia). Zmiany w src/Salon/Salon.cs czesci A:
1. pole: `Node3D kartka,kartka2; float karX;`
2. po `drz.b.AddChild(kartka);` dopisac: `kartka2=(Node3D)kartka.Duplicate(); kartka2.Position+=Vector3.Left*.007f; drz.b.AddChild(kartka2);`
3. w _Process po `kartka.Rotation=...;` dopisac: `kartka2.Rotation=new(MathF.Sin(karX*MathF.PI)*.18f,(karX+1)*MathF.PI,0);`
