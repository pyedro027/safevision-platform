export function showDiagnosticScene(B, scene, camera) {
  for (const mesh of scene.meshes) {
    mesh.isVisible = false;
    mesh.checkCollisions = false;
  }
  const foreground = camera.getForwardRay().direction.clone();
  foreground.y = 0;
  foreground.normalize();
  const origin = camera.position.clone();
  origin.y = 0;
  const across = B.Vector3.Cross(foreground, B.Axis.Y).normalize();
  scene.clearColor = new B.Color4(.55, .75, .95, 1);
  scene.imageProcessingConfiguration.toneMappingEnabled = false;
  const light = new B.HemisphericLight('QA_LUZ', B.Axis.Y, scene);
  light.intensity = .9;

  const floor = B.MeshBuilder.CreateGround('QA_PISO', {width:12, height:12}, scene);
  floor.position.copyFrom(origin);
  floor.material = new B.StandardMaterial('QA_CINZA', scene);
  floor.material.diffuseColor = new B.Color3(.28, .34, .34);
  for (const [name, offset, color] of [
    ['VERMELHO', -.7, [1, .04, .03]],
    ['AZUL', .7, [.02, .2, 1]],
  ]) {
    const cube = B.MeshBuilder.CreateBox('QA_' + name, {size:.9}, scene);
    cube.position.copyFrom(origin.add(foreground.scale(2.6)).add(across.scale(offset)));
    cube.position.y = .85;
    cube.material = new B.StandardMaterial('QA_COR_' + name, scene);
    cube.material.disableLighting = true;
    cube.material.emissiveColor = B.Color3.FromArray(color);
  }
}
