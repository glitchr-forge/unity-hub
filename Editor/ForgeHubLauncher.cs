using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using UnityEditor;
using UnityEngine;

namespace ForgeHub.Editor
{
    /// <summary>
    /// Opens Forge Hub, the free desktop app (macOS, Windows, Linux), from the editor: where its installers put it, or
    /// where it was located once by hand (kept per user). Not installed: its download page.
    /// </summary>
    public static class ForgeHubLauncher
    {
        public const string DownloadUrl = "https://github.com/glitchr-studio/unity-hub/releases/latest";
        public const string DocumentationUrl = "https://github.com/glitchr-studio/unity-hub#readme";
        const string LocatedKey = "ForgeHub.AppPath";

        /// <summary>Where the app may be, in the order looked at: the place chosen by hand first.</summary>
        public static IEnumerable<string> Candidates()
        {
            string located = EditorPrefs.GetString(LocatedKey, "");
            if (!string.IsNullOrEmpty(located)) yield return located;
            string home = Environment.GetFolderPath(Environment.SpecialFolder.UserProfile);
            switch (Application.platform)
            {
                case RuntimePlatform.OSXEditor:
                    yield return "/Applications/Forge Hub.app";
                    yield return Path.Combine(home, "Applications", "Forge Hub.app");
                    break;
                case RuntimePlatform.WindowsEditor:
                    string local = Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData);
                    string programs = Environment.GetFolderPath(Environment.SpecialFolder.ProgramFiles);
                    yield return Path.Combine(local, "Forge Hub", "Forge Hub.exe");          // the .exe installer, per user
                    yield return Path.Combine(local, "Programs", "Forge Hub", "Forge Hub.exe");
                    yield return Path.Combine(programs, "Forge Hub", "Forge Hub.exe");       // the .msi, for the machine
                    break;
                case RuntimePlatform.LinuxEditor:
                    yield return "/usr/bin/unity-hub-desktop";                                 // the .deb and .rpm
                    yield return Path.Combine(home, "Applications", "Forge Hub.AppImage");
                    yield return Path.Combine(home, ".local", "bin", "forge-hub");
                    break;
            }
        }

        /// <summary>The app's path, or null when none of the candidates is there.</summary>
        public static string Find()
        {
            foreach (string path in Candidates())
                if (File.Exists(path) || Directory.Exists(path)) return path;   // a macOS .app is a folder
            return null;
        }

        [MenuItem("Tools/Forge Hub/Open Forge Hub", false, 0)]
        public static void Open()
        {
            string app = Find();
            if (app == null)
            {
                int choice = EditorUtility.DisplayDialogComplex("Forge Hub",
                    "Forge Hub is not installed where its installers put it. Download it (free), or locate it if it is elsewhere.",
                    "Download", "Cancel", "Locate...");
                if (choice == 0) Application.OpenURL(DownloadUrl);
                else if (choice == 2 && Locate()) Open();
                return;
            }
            try
            {
                var start = Application.platform == RuntimePlatform.OSXEditor
                    ? new ProcessStartInfo("open", "-a \"" + app + "\"")
                    : new ProcessStartInfo(app);
                start.UseShellExecute = Application.platform != RuntimePlatform.OSXEditor;
                Process.Start(start);
            }
            catch (Exception e)
            {
                UnityEngine.Debug.LogError("Forge Hub could not be started from " + app + ": " + e.Message);
            }
        }

        [MenuItem("Tools/Forge Hub/Download Forge Hub", false, 20)]
        public static void Download() => Application.OpenURL(DownloadUrl);

        [MenuItem("Tools/Forge Hub/Locate Forge Hub...", false, 21)]
        public static void LocateMenu() => Locate();

        /// <summary>Asks where the app is; kept for this user. False when nothing was chosen.</summary>
        public static bool Locate()
        {
            string path = Application.platform == RuntimePlatform.OSXEditor
                ? EditorUtility.OpenFolderPanel("Forge Hub.app", "/Applications", "")
                : EditorUtility.OpenFilePanel("Forge Hub", "", Application.platform == RuntimePlatform.WindowsEditor ? "exe" : "");
            if (string.IsNullOrEmpty(path)) return false;
            EditorPrefs.SetString(LocatedKey, path);
            return true;
        }
    }

    /// <summary>Tools > Forge Hub > About: the logo, what the app does, and its buttons.</summary>
    public sealed class ForgeHubAbout : EditorWindow
    {
        const string Logo = "Packages/io.glitchr.forgehub/Editor/Images/ForgeHubLogo.png";
        const float LogoWidth = 300f;   // half the logo's 600 pixels: one picture pixel per screen pixel on a Retina display
        Texture2D logo;
        bool logoPro;

        [MenuItem("Tools/Forge Hub/About Forge Hub", false, 40)]
        public static void Open()
        {
            var w = GetWindow<ForgeHubAbout>(true, "Forge Hub");
            w.minSize = new Vector2(360, 420);
        }

        void OnGUI()
        {
            bool pro = EditorGUIUtility.isProSkin;
            if (logo == null || logoPro != pro)
            {
                logoPro = pro;
                logo = pro ? AssetDatabase.LoadAssetAtPath<Texture2D>(Logo.Replace(".png", "-White.png")) : null;
                if (logo == null) logo = AssetDatabase.LoadAssetAtPath<Texture2D>(Logo);
            }
            GUILayout.Space(12);
            if (logo != null)
            {
                float w = Mathf.Min(LogoWidth, position.width - 24), h = w * logo.height / logo.width;
                var r = GUILayoutUtility.GetRect(w, h, GUILayout.ExpandWidth(true));
                GUI.DrawTexture(new Rect(r.x + (r.width - w) * 0.5f, r.y, w, h), logo, ScaleMode.StretchToFill, true);
            }
            GUILayout.Space(10);
            var text = new GUIStyle(EditorStyles.wordWrappedLabel) { alignment = TextAnchor.UpperCenter };
            GUILayout.Label("The free desktop app for macOS, Windows and Linux: your Unity projects and editors, " +
                            "packages from every Forge store and their licences, in one app.", text);
            GUILayout.Space(10);
            string app = ForgeHubLauncher.Find();
            GUILayout.Label(app != null ? "Installed: " + app : "Not installed on this computer.", EditorStyles.centeredGreyMiniLabel);
            GUILayout.Space(6);
            if (GUILayout.Button(app != null ? "Open Forge Hub" : "Download Forge Hub", GUILayout.Height(28)))
            {
                if (app != null) ForgeHubLauncher.Open(); else ForgeHubLauncher.Download();
            }
            using (new GUILayout.HorizontalScope())
            {
                if (GUILayout.Button("Locate...")) ForgeHubLauncher.Locate();
                if (GUILayout.Button("Documentation")) Application.OpenURL(ForgeHubLauncher.DocumentationUrl);
            }
        }
    }
}
