
import * as THREE from "three";

import { GLTFLoader } from
    "three/addons/loaders/GLTFLoader.js";

import { OrbitControls } from
    "three/addons/controls/OrbitControls.js";


/* =========================================
   INITIALIZE HOMEPAGE HUMAN
========================================= */

const container = document.getElementById("human-3d");

if (container) {

    const scene = new THREE.Scene();

    const width = container.clientWidth || 600;
    const height = container.clientHeight || 500;


    /* CAMERA */

    const camera = new THREE.PerspectiveCamera(
        35,
        width / height,
        0.1,
        100
    );

    camera.position.set(0, 0, 7);


    /* RENDERER */

    const renderer = new THREE.WebGLRenderer({
        alpha: true,
        antialias: true
    });

    renderer.setPixelRatio(
        Math.min(window.devicePixelRatio, 2)
    );

    renderer.setSize(width, height);

    renderer.outputColorSpace = THREE.SRGBColorSpace;

    // Jangan memberikan warna biru buatan.
    // Gunakan material asli dari file GLB.
    renderer.toneMapping = THREE.NoToneMapping;

    container.appendChild(renderer.domElement);


    /* LIGHTING */

    const ambientLight = new THREE.AmbientLight(
        0xffffff,
        1.5
    );

    scene.add(ambientLight);


    const mainLight = new THREE.DirectionalLight(
        0xffffff,
        2
    );

    mainLight.position.set(3, 5, 6);

    scene.add(mainLight);


    const fillLight = new THREE.DirectionalLight(
        0xffffff,
        0.8
    );

    fillLight.position.set(-4, 1, 3);

    scene.add(fillLight);


    /* CONTROLS */

    const controls = new OrbitControls(
        camera,
        renderer.domElement
    );

    controls.enableDamping = true;

    controls.dampingFactor = 0.06;

    controls.enablePan = false;

    controls.minDistance = 3;

    controls.maxDistance = 12;

    controls.autoRotate = true;

    controls.autoRotateSpeed = 0.5;

    controls.target.set(0, 0, 0);


    /* MODEL LOADER */

    const loader = new GLTFLoader();


    const status = document.createElement("p");

    status.className = "hero-caption";

    status.textContent = "LOADING HUMAN MODEL...";

    container.parentElement.appendChild(status);


    loader.load(

        "/static/models/homepage/human.glb",

        function (gltf) {

            const human = gltf.scene;


            // Pertahankan material asli model.
            human.traverse(function (object) {

                if (object.isMesh) {

                    object.castShadow = true;

                    object.receiveShadow = true;

                }

            });


            // Hitung ukuran model.
            const box = new THREE.Box3().setFromObject(human);

            const size = box.getSize(new THREE.Vector3());

            const center = box.getCenter(new THREE.Vector3());


            // Sesuaikan ukuran model secara otomatis.
            const maxDimension = Math.max(
                size.x,
                size.y,
                size.z
            );


            if (maxDimension > 0) {

                const scale = 4.2 / maxDimension;

                human.scale.setScalar(scale);

            }


            // Posisikan model di tengah.
            human.position.set(

                -center.x * human.scale.x,

                -center.y * human.scale.y,

                -center.z * human.scale.z

            );


            scene.add(human);


            // Atur kamera mengikuti ukuran model.
            const scaledHeight = size.y * human.scale.y;

            const distance = Math.max(
                4.5,
                scaledHeight * 1.8
            );


            camera.position.set(
                0,
                0,
                distance
            );

            camera.lookAt(0, 0, 0);

            camera.updateProjectionMatrix();


            controls.target.set(0, 0, 0);

            controls.update();


            status.textContent = "HUMAN MODEL READY";

            console.log("Human model berhasil dimuat!");

        },


        undefined,


        function (error) {

            console.error(
                "Human model gagal dimuat:",
                error
            );

            status.textContent =
                "MODEL FAILED TO LOAD - CHECK CONSOLE";

        }

    );


    /* ANIMATION */

    function animate() {

        requestAnimationFrame(animate);

        controls.update();

        renderer.render(scene, camera);

    }

    animate();


    /* RESPONSIVE RESIZE */

    window.addEventListener("resize", function () {

        const newWidth = container.clientWidth;

        const newHeight = container.clientHeight;

        if (!newWidth || !newHeight) return;


        camera.aspect = newWidth / newHeight;

        camera.updateProjectionMatrix();


        renderer.setSize(
            newWidth,
            newHeight
        );

    });


    /* NEXT BUTTON */

    const nextButton = document.getElementById("next-button");

    if (nextButton) {

        nextButton.addEventListener("click", function () {

            document
                .getElementById("what-we-learn")
                .scrollIntoView({
                    behavior: "smooth"
                });

        });

    }

}
